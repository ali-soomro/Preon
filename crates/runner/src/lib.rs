//! Runs the tests in a Python, C or C++ file, in separate processes that can be stopped.

use regex::Regex;
use serde_json::Value;
use std::{
    cell::RefCell,
    ffi::{OsStr, OsString},
    fs,
    io::{self, Read},
    iter,
    os::unix::{ffi::OsStringExt, process::{CommandExt, ExitStatusExt}},
    path::{Path, PathBuf},
    process::{Child, Command, ExitStatus, Stdio},
    sync::{
        Arc, LazyLock, Mutex,
        atomic::{AtomicBool, AtomicU64, Ordering},
        mpsc::{RecvTimeoutError, sync_channel},
    },
    thread,
    time::{Duration, Instant},
};

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Status {
    Passed,
    Failed,
    Skipped,
}

#[derive(Clone, Debug, PartialEq)]
pub struct TestResult {
    pub name: String,
    pub status: Status,
    pub millis: f64,
    /// What went wrong, or why it was skipped.
    pub message: String,
    /// Both sides of a comparison that failed.
    pub sides: Option<(String, String)>,
    pub place: Option<(PathBuf, usize)>,
    /// The code of a test that failed, up to where it did.
    pub code: String,
    /// What the test printed.
    pub output: String,
}

#[derive(Clone, Debug, PartialEq)]
pub enum Event {
    /// Which file's tests are being run.
    File(PathBuf),
    /// What's happening now, such as the name of the running test.
    Progress(String),
    Result(TestResult),
    /// The run is over. Holds a note if there's something to explain.
    Finished(String),
}

pub struct Tools {
    pub python: Option<PathBuf>,
    pub c: Option<PathBuf>,
    pub cpp: Option<PathBuf>,
    /// The PATH for everything that's run.
    pub search_path: OsString,
    /// How long one test may take.
    pub limit: Duration,
    /// The tests belong together with the file they're for: run the tests in that one too, and
    /// run everything from its folder.
    pub both: bool,
}

/// A running test run. Dropping it stops everything it started.
pub struct Run {
    state: Arc<State>,
}

/// What a run and its thread both know.
#[derive(Default)]
struct State {
    stop: AtomicBool,
    now: Mutex<Now>,
}

/// What has to be cleaned up, also if the editor quits and the thread doesn't get to it.
#[derive(Default)]
struct Now {
    /// The process group that's running.
    group: Option<i32>,
    scratch: Option<PathBuf>,
}

impl Run {
    /// `on_event` is called from another thread. The last event is always `Finished`.
    /// Runs the tests that belong to `file`, which may be in another one.
    pub fn start(
        file: PathBuf,
        tools: impl Fn(&Path) -> Tools + Send + 'static,
        on_event: impl Fn(Event) + Send + 'static,
    ) -> Run {
        let state = Arc::new(State::default());
        let shared = state.clone();
        thread::spawn(move || {
            // Looking for files can be slow, so that's done here too.
            let mut job = Job { tools: tools(&file), file: file.clone(), other: None, texts: vec![], seen: RefCell::default(), state: shared, send: Box::new(on_event) };
            // The file whose tests to run: this one, or if it has none, a test file named after it.
            let (mut is_program, mut unreadable) = (false, None);
            let with_tests = iter::once(file.clone()).chain(test_files(&file)).any(|file| {
                let other = file != job.file;
                job.open(file, &tools);
                let found = job.has_tests_to_run(other);
                is_program |= !other && job.seen.borrow().as_ref().is_some_and(|(tests, ..)| tests[0].main);
                // Such as a missing header. Compiling it says so.
                if other && job.seen.borrow().as_ref().is_some_and(|(.., worked)| !worked) {
                    unreadable.get_or_insert(job.file.clone());
                }
                found
            });
            if !with_tests {
                // Then it's a program, or a file whose tests are all left out by an #if.
                let left_out = || test_files(&file).into_iter().find(|file| has_tests(file)).or(unreadable);
                let wanted = if is_program || has_tests(&file) { None } else { left_out() }.unwrap_or(file);
                if job.file != wanted {
                    job.open(wanted, &tools);
                }
            }
            (job.send)(Event::File(job.file.clone()));
            let note = match job.run() {
                _ if job.stopped() => "Stopped".to_string(),
                Ok(note) => note,
                Err(error) => error.to_string(),
            };
            (job.send)(Event::Finished(note));
        });
        Run { state }
    }

    pub fn stop(&self) {
        self.state.stop.store(true, Ordering::Relaxed);
    }
}

impl Drop for Run {
    fn drop(&mut self) {
        self.stop();
        // Right away, because the thread that would do it ends when the editor quits.
        let mut now = self.state.now.lock().unwrap();
        if let Some(group) = now.group {
            kill_group(group);
        }
        if let Some(scratch) = now.scratch.take() {
            let _ = fs::remove_dir_all(scratch);
        }
    }
}

#[derive(Clone, Copy, PartialEq)]
enum Kind {
    Python,
    C,
    Cpp,
}

fn kind(file: &Path) -> Option<Kind> {
    match file.extension()?.to_str()?.to_lowercase().as_str() {
        "py" => Some(Kind::Python),
        "c" => Some(Kind::C),
        "cpp" | "cc" | "cxx" => Some(Kind::Cpp),
        _ => None,
    }
}

pub fn can_run(file: &Path) -> bool {
    kind(file).is_some()
}

static PYTHON_TESTS: LazyLock<Regex> =
    LazyLock::new(|| Regex::new(r"(?m)^(async\s+)?def\s+test|^class\s+(Test\w*|\w+\(.*TestCase.*\))").unwrap());
static C_TESTS: LazyLock<Regex> = LazyLock::new(|| {
    // What's in the parentheses of noexcept, with more of them in it.
    let inside = (0..5).fold("[^()]*".to_string(), |inside, _| format!(r"(?:[^()]|\({inside}\))*"));
    Regex::new(&format!(r#"^(?:static\s+|inline\s+|extern\s*"\s*)*void\s+(test\w*)\s*\(\s*(?:void\s*)?\)\s*(?:noexcept\s*(?:\({inside}\)\s*)?)?$"#)).unwrap()
});
static C_TEST_LIKE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\b(test_\w+)\s*\([^()]*\)[^()=]*$").unwrap());
static C_VOID_TEST: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\bvoid\s+(test\w*)\s*\(\s*(?:void\s*)?\)").unwrap());
static C_SPELLED: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\bvoid\s+(test\w*)\s*$").unwrap());
static C_ANNOUNCED: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\bvoid\s+test\w*\s*\(\s*(?:void\s*)?\)\s*(?:noexcept\s*)?$").unwrap());
static C_NAMESPACE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"^(?:inline\s+)?namespace\b\s*((?:\w+\s*(?:::\s*(?:inline\s+)?\w+\s*)*)?)$").unwrap());
static C_INLINE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\binline\s").unwrap());
/// After the name, and in <>, there can be parentheses: `struct S : function<void()>`.
static C_CLASS: LazyLock<Regex> = LazyLock::new(|| {
    let any = r"(?:[^()]|\((?:[^()]|\([^()]*\))*\))*";
    Regex::new(&format!(r"\b(?:class|struct|union)\b(?:[^()<:]|::|<{any}>)*(?::{any})?$")).unwrap()
});
static C_TEMPLATE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\btemplate\s*<").unwrap());
static C_MAIN: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"(?:^|[^:\w])main\s*\([^()]*\)[^()=]*$").unwrap());
/// A macro such as `#define ll long long`, which can't make a test, or something that a test is in.
static C_PLAIN_MACRO: LazyLock<Regex> = LazyLock::new(|| Regex::new(r#"^\s+\w+(?:\s[\w\s.:<>,*&+/'"-]*)?$"#).unwrap());
static C_MACRO_WORDS: LazyLock<Regex> = LazyLock::new(|| Regex::new("(?i)test|main|void|namespace|class|struct|union|extern").unwrap());
/// A name that's reserved for the system, whose headers have macros such as `__CONCAT(test_, a)`.
static C_SYSTEM_NAME: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\b_[_A-Z]").unwrap());
/// Says nothing about what something is.
static C_ATTRIBUTE: LazyLock<Regex> =
    LazyLock::new(|| Regex::new(r"\[\[[^\]]*\]\]|\b(?:__attribute__|alignas)\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)").unwrap());

#[derive(Clone, Default)]
struct CTests {
    /// With their namespaces, such as `math::test_add`.
    names: Vec<String>,
    /// The first and last line inside each of them, from 1.
    bodies: Vec<(usize, usize)>,
    /// The line where each of them starts, with its brace. It's the one that the compiler says: it
    /// doesn't count lines inside of a comment or a text, until the next one begins.
    starts: Vec<usize>,
    /// Look like tests, but can't be called as one.
    unusable: Vec<String>,
    /// Would be tests, but it isn't clear what they're inside of.
    unclear: Vec<String>,
    /// Whether there's a main function.
    main: bool,
    /// Everything that's written out as a test, wherever it is: its name, and the line where its
    /// parentheses are.
    spelled: Vec<(String, usize)>,
    /// The same line for each of the tests.
    heads: Vec<usize>,
    /// Which of the tests are made by macros, if the compiler was asked.
    by_macro: Vec<bool>,
    /// Whether it depends on an #if or a macro what's there.
    depends: bool,
    /// The files in quotes that it includes, which can have macros too.
    includes: Vec<String>,
    /// The names of its macros that are harmless, unless they're the name of a namespace.
    macros: Vec<String>,
    /// Whether a #line says that its lines come from somewhere else.
    renumbered: bool,
}

/// Whether this is one of the headers that come with C++, such as `<vector>` or `<math.h>`. Their
/// macros never make tests, unless they have a name that's reserved for the system.
fn is_standard_header(name: &str) -> bool {
    static STANDARD: LazyLock<Regex> = LazyLock::new(|| {
        let new = "algorithm|any|array|atomic|barrier|bit|bitset|charconv|chrono|codecvt|compare|complex|concepts|condition_variable|coroutine|debugging|deque|exception|execution|expected|filesystem|flat_map|flat_set|format|forward_list|fstream|functional|future|generator|hazard_pointer|inplace_vector|initializer_list|iomanip|ios|iosfwd|iostream|istream|iterator|latch|limits|linalg|list|locale|map|mdspan|memory|memory_resource|mutex|new|numbers|numeric|optional|ostream|print|queue|random|ranges|ratio|rcu|regex|scoped_allocator|semaphore|set|shared_mutex|simd|source_location|span|spanstream|sstream|stack|stacktrace|stdexcept|stdfloat|stop_token|streambuf|string|string_view|strstream|syncstream|system_error|text_encoding|thread|tuple|type_traits|typeindex|typeinfo|unordered_map|unordered_set|utility|valarray|variant|vector|version";
        let old = "assert|complex|ctype|errno|fenv|float|inttypes|iso646|limits|locale|math|setjmp|signal|stdalign|stdarg|stdatomic|stdbool|stddef|stdint|stdio|stdlib|string|tgmath|threads|time|uchar|wchar|wctype";
        Regex::new(&format!(r"^<(?:{new}|c(?:{old})|bits/stdc\+\+\.h|(?:{old})\.h)>")).unwrap()
    });
    STANDARD.is_match(name)
}

impl CTests {
    /// With tests from macros and a main, a file can have its own way of counting what failed too.
    /// Then only that main knows it.
    fn has_own_checks(&self) -> bool {
        self.main && self.by_macro.contains(&true)
    }

    fn is_empty(&self) -> bool {
        self.names.is_empty() && self.unusable.is_empty() && self.unclear.is_empty()
    }
}

/// The rest of a raw string, such as R"(a)", from after its first quote. Returns how many lines it
/// went on for.
fn skip_raw(chars: &mut std::iter::Peekable<std::str::Chars>) -> usize {
    let mark: String = std::iter::from_fn(|| chars.next_if(|c| *c != '(')).collect();
    let (end, mut seen) = (format!("){mark}\""), String::new());
    for c in chars.by_ref() {
        seen.push(c);
        if seen.ends_with(&end) {
            break;
        }
    }
    seen.matches('\n').count()
}

/// Skips the ends of lines that go on in the next one, because of a backslash. C++ takes those out
/// before anything else, even in the middle of an escape such as \n. Returns how many.
fn skip_joints(chars: &mut std::iter::Peekable<std::str::Chars>) -> usize {
    let mut lines = 0;
    while chars.peek() == Some(&'\\') {
        let mut ahead = chars.clone();
        ahead.next();
        while ahead.next_if(|c| matches!(c, ' ' | '\t' | '\r')).is_some() {}
        if ahead.next() != Some('\n') {
            break;
        }
        (*chars, lines) = (ahead, lines + 1);
    }
    lines
}

/// How the raw string that's still open after this line ends, such as `)a"` for R"a(. There are no
/// comments in it. `open` is the one from the lines before.
fn open_raw(line: &str, mut open: Option<String>) -> Option<String> {
    let mut rest = line;
    loop {
        if let Some(end) = open {
            let Some(at) = rest.find(&end) else { return Some(end) };
            rest = &rest[at + end.len()..];
        }
        let quote = rest.find(['"', '\''])?;
        let (before, from) = rest.split_at(quote);
        if from.starts_with('"') && before.ends_with('R') {
            let (mark, text) = from[1..].split_once('(')?;
            (open, rest) = (Some(format!("){mark}\"")), text);
        } else if from.starts_with('\'') && before.rsplit(|c: char| !c.is_ascii_alphanumeric()).next().is_some_and(|word| word.starts_with(|c: char| c.is_ascii_digit())) {
            // Between digits, as in 1'000.
            (open, rest) = (None, &from[1..]);
        } else {
            let mut chars = from[1..].chars().peekable();
            let _ = skip_quotes(&mut chars, from.chars().next()?);
            (open, rest) = (None, &from[from.len() - chars.map(char::len_utf8).sum::<usize>()..]);
        }
    }
}

/// What's left of something in these quotes, but not further than the line. Returns how many lines
/// it went on for.
fn skip_quotes(chars: &mut std::iter::Peekable<std::str::Chars>, quote: char) -> usize {
    let mut lines = skip_joints(chars);
    while let Some(next) = chars.next_if(|next| *next != '\n') && next != quote {
        lines += skip_joints(chars);
        if next == '\\' {
            // Also a quote.
            chars.next_if(|next| *next != '\n');
            lines += skip_joints(chars);
        }
    }
    lines
}

/// The rest of a // comment, which goes on in the next line after a backslash. Returns how many
/// lines it went on for.
fn skip_line(chars: &mut std::iter::Peekable<std::str::Chars>) -> usize {
    let (mut joined, mut lines) = (false, 0);
    while let Some(c) = chars.next_if(|c| *c != '\n' || joined) {
        joined = joins_next(joined, c);
        lines += usize::from(c == '\n');
    }
    lines
}

/// Whether the next line belongs to this one after another character. That's so after a
/// backslash, and spaces after that don't matter.
fn joins_next(joined: bool, c: char) -> bool {
    c == '\\' || joined && matches!(c, ' ' | '\t' | '\r')
}

/// What an open brace belongs to.
#[derive(Clone, PartialEq)]
enum Brace {
    /// A namespace, with its name. Without one, it's what's in `extern "C"`.
    Space(String),
    /// A namespace without a name.
    Unnamed,
    Class,
    Other,
}

/// An open #if.
struct If {
    /// Whether this part of it may be compiled.
    on: bool,
    /// Whether an earlier part or this one surely is. Only 0 and 1 are understood.
    done: bool,
    /// The open braces and the unfinished text before it, where each part starts again.
    start: (Vec<Brace>, String),
    /// The same after the first part that may be compiled, where it goes on after the #endif.
    end: Option<(Vec<Brace>, String)>,
}

/// The first and last line between two braces, from 1. The lines with the braces themselves only
/// count if there's something else on them.
fn lines_inside(text: &str, start: usize, end: usize) -> (usize, usize) {
    let line = |at: usize| text[..at].matches('\n').count() + 1;
    let first = line(start) + usize::from(text[start..end].lines().next().is_none_or(|rest| rest.trim().is_empty()));
    let last = line(end) - usize::from(text[start..end].rsplit('\n').next().is_some_and(|rest| rest.trim().is_empty()));
    if first <= last { (first, last) } else { (line(start), line(start)) }
}

/// The lines of a test that a macro on this line makes: inside the braces after its call, as in
/// `TEST(a) {`, or inside the call itself, as in `TEST(a, ...)`.
fn lines_from(text: &str, line: usize) -> Option<(usize, usize)> {
    let from = text.split_inclusive('\n').take(line - 1).map(str::len).sum::<usize>();
    let mut chars = text[from..].chars().peekable();
    let at = |chars: &std::iter::Peekable<std::str::Chars>| text.len() - chars.clone().map(char::len_utf8).sum::<usize>();
    // What closes the part that's being read, how deep it is, and where it starts.
    let (mut close, mut depth, mut start, mut previous) = (' ', 0, 0, ' ');
    // Without a call, only its braces can come after the line with the macro.
    let mut next_line = false;
    // Whether the word that's being read is a number, where an apostrophe separates digits.
    let mut number: Option<bool> = None;
    while let Some(c) = chars.next() {
        let before = std::mem::replace(&mut previous, c);
        next_line |= c == '\n';
        if c == '\'' && number == Some(true) {
            continue;
        }
        number = (c.is_ascii_alphanumeric() || c == '_').then(|| number.unwrap_or(c.is_ascii_digit()));
        match c {
            '/' if chars.peek() == Some(&'/') => drop(skip_line(&mut chars)),
            '/' if chars.peek() == Some(&'*') => {
                let mut last = ' ';
                chars.next();
                while let Some(c) = chars.next() && !(last == '*' && c == '/') {
                    last = c;
                }
            }
            _ if start == 0 && next_line && !c.is_whitespace() && c != '{' => return None,
            '"' if before == 'R' => drop(skip_raw(&mut chars)),
            '"' | '\'' => drop(skip_quotes(&mut chars, c)),
            '(' | '{' if depth == 0 => (close, depth, start) = (if c == '(' { ')' } else { '}' }, 1, at(&chars)),
            '(' if close == ')' => depth += 1,
            '{' if close == '}' => depth += 1,
            _ if c == close && depth > 1 => depth -= 1,
            _ if c == close && depth == 1 => {
                let end = at(&chars) - 1;
                static COMMENTS: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"^(?:\s|//[^\n]*|/\*(?s:.*?)\*/)*").unwrap());
                let rest = &text[end + 1..];
                if c == '}' || !rest[COMMENTS.find(rest).map_or(0, |found| found.end())..].starts_with(['(', '{']) {
                    return Some(lines_inside(text, start, end));
                }
                depth = 0;
            }
            _ => {}
        }
    }
    None
}

/// Finds test functions in C or C++ by following its braces.
fn c_tests(text: &str) -> CTests {
    let text = text.trim_start_matches('\u{feff}');
    let (mut tests, mut head) = (CTests::default(), String::new());
    let mut open: Vec<Brace> = vec![];
    // Which test is being read, how deep it is, and where its brace is.
    let mut test: Option<(usize, usize, usize)> = None;
    // Functions in a class aren't tests, and main can't be inside anything. But what's inside of
    // something is only certain if every brace has a partner.
    let (mut members, mut inner_main, mut uneven) = (vec![], false, false);
    let mut chars = text.chars().peekable();
    let (mut line_start, mut previous) = (true, ' ');
    // Whether the word that's being read is a number.
    let mut number: Option<bool> = None;
    let mut ifs: Vec<If> = vec![];
    // How many lines comments and texts went on for since the last line began.
    let mut inside = 0;
    loop {
        // Also a line that goes on in the next one, because of a backslash.
        inside += skip_joints(&mut chars);
        let Some(c) = chars.next() else { break };
        if c == '\n' {
            inside = 0;
        }
        let first = line_start;
        line_start = c == '\n' || (line_start && c.is_whitespace());
        if first && !line_start && !(c == '/' && matches!(chars.peek(), Some('/' | '*'))) {
            // A line begins with the first thing that isn't a comment.
            inside = 0;
        }
        let before = std::mem::replace(&mut previous, c);
        // An apostrophe can also separate digits: 1'000.
        if c == '\'' && number == Some(true) && chars.peek().is_some_and(char::is_ascii_alphanumeric) {
            continue;
        }
        let in_word = c.is_ascii_alphanumeric() || c == '_';
        number = in_word.then(|| number.unwrap_or(c.is_ascii_digit()));
        let skipped = ifs.iter().any(|part| !part.on);
        match c {
            '/' if chars.peek() == Some(&'/') => drop(skip_line(&mut chars)),
            '/' if chars.peek() == Some(&'*') => {
                chars.next();
                let mut last = ' ';
                for c in chars.by_ref() {
                    inside += usize::from(c == '\n');
                    if last == '*' && c == '/' {
                        break;
                    }
                    last = c;
                }
                head.push(' ');
                // A # can follow it.
                line_start = first;
            }
            '"' if before == 'R' => inside += skip_raw(&mut chars),
            // Not compiled. But something in quotes still can't start a comment, and can be
            // left open, as in "don't".
            _ if skipped && !(c == '#' && first) => {
                if matches!(c, '"' | '\'') {
                    let _ = skip_quotes(&mut chars, c);
                }
            }
            // Preprocessor lines, including those continued with a backslash.
            '#' if first => {
                let (mut last, mut text, mut joined) = (' ', String::new(), false);
                let mut quoted = String::new();
                let mut number: Option<bool> = None;
                while let Some(c) = chars.next_if(|c| *c != '\n' || joined) {
                    joined = joins_next(joined, c);
                    if c == '\n' {
                        text.truncate(text.trim_end().trim_end_matches('\\').len());
                        (last, _) = (' ', text.push(' '));
                        continue;
                    }
                    if c == '/' && last == '/' {
                        text.pop();
                        let _ = skip_line(&mut chars);
                        break;
                    }
                    if c == '*' && last == '/' {
                        // A comment, which can go on in the next lines.
                        text.pop();
                        last = ' ';
                        while let Some(c) = chars.next() && !(last == '*' && c == '/') {
                            last = c;
                        }
                        (last, _) = (' ', text.push(' '));
                        continue;
                    }
                    let separator = c == '\'' && number == Some(true);
                    let in_word = separator || c.is_ascii_alphanumeric() || c == '_';
                    number = in_word.then(|| number.unwrap_or(c.is_ascii_digit()));
                    match c {
                        '"' if last == 'R' => drop(skip_raw(&mut chars)),
                        '"' | '\'' if !separator => {
                            quoted = chars.clone().take_while(|next| *next != c && *next != '\n').collect();
                            let _ = skip_quotes(&mut chars, c);
                        }
                        _ => {}
                    }
                    last = c;
                    text.push(c);
                }
                let (word, condition) = text.trim().split_at(text.trim().find(|c: char| !c.is_alphabetic()).unwrap_or(text.trim().len()));
                let part = |done: bool| match condition.trim().trim_matches(['(', ')']).trim() {
                    "0" | "false" if word.ends_with("if") => (false, done),
                    "1" | "true" if word.ends_with("if") => (!done, true),
                    _ => (!done, done),
                };
                match word {
                    "line" | "" if !skipped => tests.renumbered |= !condition.is_empty(),
                    "define" if !skipped => {
                        tests.depends |= !C_PLAIN_MACRO.is_match(condition) || C_MACRO_WORDS.is_match(condition) || C_SYSTEM_NAME.is_match(condition);
                        // It can be the name of a file that's included.
                        if quoted.contains('.') {
                            tests.depends = true;
                            tests.includes.push(quoted);
                        }
                        tests.macros.extend(condition.split_whitespace().next().map(str::to_string));
                    }
                    "include" | "import" if !skipped && !quoted.is_empty() => tests.includes.push(quoted),
                    "include" | "import" if !skipped => tests.depends |= !is_standard_header(condition.trim()),
                    "if" | "ifdef" | "ifndef" => {
                        let (on, done) = part(false);
                        tests.depends |= on && !done;
                        ifs.push(If { on, done, start: (open.clone(), head.clone()), end: None });
                    }
                    "endif" => {
                        if let Some(end) = ifs.pop().and_then(|last| last.end) {
                            (open, head) = end;
                        }
                    }
                    _ if word.starts_with("el") => {
                        if let Some(last) = ifs.last_mut() {
                            let end = (open, head);
                            (open, head) = last.start.clone();
                            if last.on && last.end.is_none() {
                                last.end = Some(end);
                            }
                            (last.on, last.done) = part(last.done);
                            tests.depends |= word != "else" && last.on && !last.done;
                        }
                    }
                    _ => {}
                }
            }
            '"' | '\'' => {
                inside += skip_quotes(&mut chars, c);
                head.push('"');
            }
            '{' => {
                let start = C_ATTRIBUTE.replace_all(&head, " ");
                let start = start.trim();
                let reachable = open.iter().all(|brace| matches!(brace, Brace::Space(_) | Brace::Unnamed));
                tests.depends |= reachable && C_SYSTEM_NAME.is_match(start);
                let mut what = if C_CLASS.is_match(start) { Brace::Class } else { Brace::Other };
                if let Some(space) = C_NAMESPACE.captures(start) {
                    tests.depends |= space[1].split(|c: char| !c.is_alphanumeric() && c != '_').any(|name| tests.macros.iter().any(|other| other == name));
                    let name: String = C_INLINE.replace_all(&space[1], "").split_whitespace().collect();
                    what = if name.is_empty() { Brace::Unnamed } else { Brace::Space(name) };
                } else if start == "extern \"" {
                    what = Brace::Space(String::new());
                } else if let Some(found) = C_TESTS.captures(start).filter(|_| reachable) {
                    let spaces = open.iter().filter_map(|brace| if let Brace::Space(name) = brace { Some(name.as_str()) } else { None });
                    let name = spaces.filter(|name| !name.is_empty()).chain([&found[1]]).collect::<Vec<_>>().join("::");
                    let at = text.len() - chars.clone().map(char::len_utf8).sum::<usize>();
                    test = Some((tests.names.len(), open.len(), at));
                    // Two parts of an #if can have one with the same name.
                    tests.names.push(name);
                    tests.starts.push(text[..at].matches('\n').count() + 1 - inside);
                    tests.heads.push(tests.spelled.last().map_or(0, |(_, line)| *line));
                    // Unless it isn't finished yet, this is filled in later.
                    tests.bodies.push((0, 0));
                } else if C_MAIN.is_match(start) {
                    let outside = open.iter().all(|brace| *brace == Brace::Space(String::new()));
                    *if outside { &mut tests.main } else { &mut inner_main } = true;
                } else if let Some(test) = C_TEST_LIKE.captures(start).filter(|_| reachable) {
                    tests.unusable.push(test[1].to_string());
                } else if let Some(test) = C_VOID_TEST.captures(start).filter(|test| test[1].starts_with("test_") || !C_TEMPLATE.is_match(start)) {
                    // There are no functions directly inside functions.
                    let list = if reachable { &mut tests.unusable } else if open.last() == Some(&Brace::Class) { &mut members } else { &mut tests.unclear };
                    list.push(test[1].to_string());
                }
                open.push(what);
                head.clear();
            }
            '}' => {
                uneven |= open.pop().is_none();
                if open.is_empty() {
                    members.clear();
                }
                head.clear();
                if let Some((number, _, start)) = test.filter(|(_, depth, _)| open.len() <= *depth) {
                    tests.bodies[number] = lines_inside(text, start, text.len() - chars.clone().map(char::len_utf8).sum::<usize>() - 1);
                    test = None;
                }
            }
            ';' => {
                // Only announced here.
                if head.contains("test") && C_ANNOUNCED.is_match(&C_ATTRIBUTE.replace_all(&head, " ")) {
                    tests.spelled.pop();
                }
                head.clear();
            }
            c => {
                let is_test = || head.trim_end().rsplit(|c: char| !c.is_alphanumeric() && c != '_').next().is_some_and(|word| word.starts_with("test"));
                if c == '('
                    && is_test()
                    && let Some(found) = C_SPELLED.captures(&C_ATTRIBUTE.replace_all(&head, " "))
                {
                    let at = text.len() - chars.clone().map(char::len_utf8).sum::<usize>();
                    tests.spelled.push((found[1].to_string(), text[..at].matches('\n').count() + 1 - inside));
                }
                head.push(c);
            }
        }
    }
    let uneven = uneven || !open.is_empty();
    if uneven {
        tests.unclear.extend(members);
        tests.main |= inner_main;
    }
    // Perhaps it only looks as if one can't be called.
    tests.depends |= uneven || !tests.unusable.is_empty() || !tests.unclear.is_empty();
    tests
}

/// As it's written. In C and C++, only the compiler knows which of them are there.
fn has_tests(file: &Path) -> bool {
    let Ok(text) = fs::read_to_string(file) else { return false };
    if kind(file) == Some(Kind::Python) { PYTHON_TESTS.is_match(&text) } else { !c_tests(&text).is_empty() }
}

/// The test files that are named after this one.
fn test_files(file: &Path) -> Vec<PathBuf> {
    let (Some(folder), Some(stem), Some(extension)) = (file.parent(), file.file_stem(), file.extension()) else { return vec![] };
    let (stem, extension) = (stem.to_string_lossy(), extension.to_string_lossy());
    let names = [format!("test_{stem}.{extension}"), format!("{stem}_test.{extension}")];
    let files = [folder.to_path_buf(), folder.join("tests")].into_iter().flat_map(|folder| names.each_ref().map(|name| folder.join(name)));
    files.filter(|file| file.is_file()).collect()
}

/// The file that a test file is named after: `two_sum.py` for `tests/test_two_sum.py`.
fn tested_file(test: &Path) -> Option<PathBuf> {
    let (folder, stem, extension) = (test.parent()?, test.file_stem()?.to_str()?, test.extension()?.to_str()?);
    let name = format!("{}.{extension}", stem.strip_prefix("test_").or_else(|| stem.strip_suffix("_test"))?);
    let above = folder.parent().filter(|_| folder.ends_with("tests"));
    [Some(folder), above].into_iter().flatten().map(|folder| folder.join(&name)).find(|file| file.is_file())
}

/// Finds a file and a line in it in what a tool printed.
fn mentions(file: &Path) -> Option<Regex> {
    // Apple's tools garble anything that isn't plain ASCII, but it never becomes ASCII.
    let name = file.file_name()?.to_string_lossy().into_owned();
    let mut pattern = String::new();
    for c in name.chars() {
        if c.is_ascii() {
            pattern += &regex::escape(&c.to_string());
        } else if !pattern.ends_with("]+") {
            pattern += r"[^\x00-\x7F]+";
        }
    }
    Regex::new(&format!(r#"(?:^|[\s/"'(])({pattern})(?::|", line )(\d+)"#)).ok()
}

/// Where a test's code is: its file, and the first and last line inside it, from 1.
type Origin = (PathBuf, (usize, usize));

/// The line where the C or C++ statement that starts on this one ends. Lines count from 1.
fn statement_end(text: &str, line: usize) -> usize {
    let start = text.split_inclusive('\n').take(line.saturating_sub(1)).map(str::len).sum::<usize>();
    let (mut at, mut depth) = (line, 0);
    let mut chars = text[start..].chars().peekable();
    // The last one that isn't a space.
    let mut before = ' ';
    while let Some(c) = chars.next() {
        // A block, such as a loop's, starts after its condition.
        let block = c == '{' && before == ')';
        // An apostrophe can also separate digits: 1'000.
        let separator = c == '\'' && before.is_ascii_hexdigit();
        if !c.is_whitespace() {
            before = c;
        }
        match c {
            _ if separator => {}
            '\n' => at += 1,
            '/' if chars.peek() == Some(&'/') => at += skip_line(&mut chars),
            '/' if chars.peek() == Some(&'*') => {
                let mut last = ' ';
                for c in chars.by_ref().skip(1) {
                    at += usize::from(c == '\n');
                    if last == '*' && c == '/' {
                        break;
                    }
                    last = c;
                }
            }
            '"' | '\'' => at += skip_quotes(&mut chars, c),
            '(' | '[' | '{' => depth += 1,
            ')' | ']' | '}' => depth -= 1,
            _ => {}
        }
        // The end of a loop's or function's first line, or of whatever is around it, counts too.
        if depth < 0 || (depth == 0 && c == ';') || (depth == 1 && block) {
            return at;
        }
    }
    line
}

/// How many lines of a test are shown.
const MOST: usize = 14;

/// The lines of a test, up to the one that failed if that's known.
fn code_of(text: &str, (first, last): (usize, usize), failed_at: Option<usize>) -> String {
    let lines: Vec<&str> = text.lines().collect();
    let failed_at = failed_at.filter(|line| (first..=last).contains(line));
    let (from, to) = match failed_at {
        Some(line) => (first.max((line + 1).saturating_sub(MOST)), line),
        None => (first, last.min(first + MOST - 1)),
    };
    let Some(body) = lines.get(from.saturating_sub(1)..to.min(lines.len())) else { return String::new() };
    let indent = |line: &&&str| line.len() - line.trim_start().len();
    let least = body.iter().filter(|line| !line.trim().is_empty()).map(|line| indent(&line)).min().unwrap_or(0);
    let mut code: Vec<&str> = body.iter().map(|line| line.get(least..).unwrap_or("")).collect();
    if from > first {
        code.insert(0, "…");
    }
    if failed_at.is_none() && to < last {
        code.push("…");
    }
    code.join("\n").trim_end().to_string()
}

/// `tests/../two_sum.cpp` is the same file as `two_sum.cpp`, which may be open already.
fn tidy(path: PathBuf) -> PathBuf {
    fs::canonicalize(&path).unwrap_or(path)
}

/// A path in the compiler's output, with bytes such as \\303.
fn unescaped(text: &str) -> PathBuf {
    let (mut path, mut rest) = (vec![], text.as_bytes());
    while let [first, more @ ..] = rest {
        let (byte, more) = match (first, more) {
            (b'\\', [a @ b'0'..=b'3', b @ b'0'..=b'7', c @ b'0'..=b'7', more @ ..]) => ((a - b'0') * 64 + (b - b'0') * 8 + (c - b'0'), more),
            (b'\\', [next, more @ ..]) => (*next, more),
            _ => (*first, more),
        };
        path.push(byte);
        rest = more;
    }
    OsString::from_vec(path).into()
}

/// Only the options that decide what's in a file. Others can write files, which would end up in the
/// project, or change how the answer looks.
fn flags_for_looking(flags: Vec<OsString>) -> Vec<OsString> {
    // These can have what they need in the next one.
    const PAIRS: &[&str] = &[
        "-I", "-D", "-U", "-F", "-x", "-include", "-imacros", "-isystem", "-iquote", "-idirafter", "-iframework", "-isysroot", "-iprefix",
        "-iwithprefix", "-iwithprefixbefore", "-include-pch", "-target", "-arch", "-working-directory", "--sysroot",
    ];
    const SINGLE: &[&str] = &["-std", "--std", "-stdlib", "--target", "-nostd", "-ansi", "-pthread", "-f", "-m", "-O", "-W"];
    const NEVER: &[&str] = &["-ftime", "-fcrash", "-fdiagnostics", "-Wa,", "-Wl,"];
    let (mut kept, mut flags) = (vec![], flags.into_iter());
    while let Some(flag) = flags.next() {
        let name = flag.to_string_lossy().into_owned();
        if PAIRS.contains(&name.as_str()) {
            kept.push(flag);
            kept.extend(flags.next());
        } else if let Some(passed) = name.strip_prefix("-Wp,") {
            // What each of them needs can be in the next part too.
            let mut parts = passed.split(',');
            let mut fine = true;
            while let Some(part) = parts.next() {
                fine &= ["-D", "-U", "-I"].iter().any(|start| part.starts_with(start)) && (part.len() > 2 || parts.next().is_some());
            }
            if fine {
                kept.push(flag);
            }
        } else if PAIRS.iter().chain(SINGLE).any(|start| name.starts_with(start)) && !NEVER.iter().any(|start| name.starts_with(start)) {
            kept.push(flag);
        }
    }
    kept
}

/// A folder that's deleted when the run ends.
struct Scratch(PathBuf);

impl Scratch {
    fn new() -> io::Result<Self> {
        static NEXT: AtomicU64 = AtomicU64::new(0);
        let name = format!("editor-run-{}-{}", std::process::id(), NEXT.fetch_add(1, Ordering::Relaxed));
        let folder = std::env::temp_dir().join(name);
        // Leftovers from a crashed run with the same process number.
        let _ = fs::remove_dir_all(&folder);
        fs::create_dir(&folder)?;
        Ok(Scratch(folder))
    }
}

impl Drop for Scratch {
    fn drop(&mut self) {
        let _ = fs::remove_dir_all(&self.0);
    }
}

struct Job {
    file: PathBuf,
    /// The file these tests are for, if its own tests should run too.
    other: Option<PathBuf>,
    /// What was in both when the run started. You may go on editing meanwhile.
    texts: Vec<(String, PathBuf)>,
    /// What the compiler sees in them, if it has been asked already.
    seen: RefCell<Option<Seen>>,
    tools: Tools,
    state: Arc<State>,
    send: Box<dyn Fn(Event) + Send>,
}

/// The tests in each file, the names of those that an #if leaves out, and whether the compiler
/// could read it all.
type Seen = (Vec<CTests>, Vec<String>, bool);

/// Whether it worked, the text of each file that's included, and whether a header has a main.
type Preprocessed = (bool, Vec<Option<String>>, bool);

/// Where a line came from.
#[derive(Clone, Copy, PartialEq)]
enum Pipe {
    Output,
    Errors,
}

/// How a process ended.
enum Ended {
    Exited(ExitStatus),
    TimedOut,
    Stopped,
}

/// What a test exits with once it has run to its end, because exit(0) in an answer mustn't count.
const FINISHED: i32 = 87;
const MAX_OUTPUT: usize = 100_000;
/// Longer lines are split. Results are always much shorter than this.
const MAX_LINE: usize = 4 << 20;

impl Job {
    fn scratch(&self) -> io::Result<Scratch> {
        let mut now = self.state.now.lock().unwrap();
        let scratch = Scratch::new()?;
        now.scratch = Some(scratch.0.clone());
        Ok(scratch)
    }

    fn stopped(&self) -> bool {
        self.state.stop.load(Ordering::Relaxed)
    }

    fn text(&self, file: &Path) -> &str {
        self.texts.iter().find(|(_, other)| other == file).map_or("", |(text, _)| text)
    }

    /// `at` is the line of the test itself that failed, if the place is in the answer.
    fn report(&self, mut result: TestResult, origin: Option<Origin>, at: Option<usize>) {
        if result.status == Status::Failed
            && let Some((file, body)) = origin
        {
            let line = result.place.as_ref().filter(|(place, _)| *place == file).map(|(_, line)| *line);
            let (text, mut at) = (self.text(&file), at.or(line));
            // All of the statement, if it's written over several lines. Python says so itself.
            if kind(&file) != Some(Kind::Python) {
                at = at.map(|line| statement_end(text, line).min(body.1.max(line)));
            }
            result.code = code_of(text, body, at);
        }
        (self.send)(Event::Result(result));
    }

    fn open(&mut self, file: PathBuf, tools: impl Fn(&Path) -> Tools) {
        self.tools = tools(&file);
        // In C and C++, a macro can hide them.
        let has_tests = |other: &PathBuf| kind(other) != Some(Kind::Python) || has_tests(other);
        self.other = tested_file(&file).filter(|other| self.tools.both && has_tests(other));
        let files = iter::once(file.clone()).chain(self.other.clone());
        self.texts = files.map(|file| (fs::read_to_string(&file).unwrap_or_default(), file)).collect();
        self.file = file;
        self.seen.take();
    }

    fn run(&self) -> io::Result<String> {
        let missing = |what: &str| io::Error::new(io::ErrorKind::NotFound, format!("{what} isn't installed"));
        match kind(&self.file) {
            None => Err(io::Error::other("Only Python, C and C++ files can be run so far")),
            Some(Kind::Python) => {
                let python = self.tools.python.as_ref().ok_or_else(|| missing("Python"))?;
                if has_tests(&self.file) { self.python_tests(python) } else { self.program(self.command(python).arg("-u").arg(&self.file)) }
            }
            Some(Kind::C) => self.compiled(self.tools.c.as_ref().ok_or_else(|| missing("A C compiler"))?, "c"),
            Some(Kind::Cpp) => self.compiled(self.tools.cpp.as_ref().ok_or_else(|| missing("A C++ compiler"))?, "cpp"),
        }
    }

    fn command(&self, program: impl AsRef<OsStr>) -> Command {
        let mut command = Command::new(program);
        let near = tested_file(&self.file).filter(|_| self.tools.both);
        command
            .current_dir(near.as_ref().unwrap_or(&self.file).parent().unwrap_or(Path::new("/")))
            .env("PATH", &self.tools.search_path)
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .env("PYTHONIOENCODING", "utf-8")
            .stdin(Stdio::null())
            .stdout(Stdio::piped())
            .stderr(Stdio::piped())
            // Its own group, so stopping it also stops anything it started.
            .process_group(0);
        command
    }

    /// Runs a process, passing on each line. `limit` is the longest it may go without a
    /// line for which `on_line` returns true.
    fn watch(&self, command: &mut Command, limit: Option<Duration>, mut on_line: impl FnMut(String, Pipe) -> bool) -> io::Result<Ended> {
        let mut child = {
            // Locked meanwhile, so the run can't be dropped without knowing about this one.
            let mut now = self.state.now.lock().unwrap();
            if self.stopped() {
                return Ok(Ended::Stopped);
            }
            let child = command.spawn()?;
            now.group = Some(child.id() as i32);
            Group(child, self.state.clone())
        };
        // A small queue makes a program that prints endlessly wait, instead of filling memory.
        let (send, lines) = sync_channel(256);
        let pipes: [(Box<dyn Read + Send>, Pipe); 2] =
            [(Box::new(child.0.stdout.take().unwrap()), Pipe::Output), (Box::new(child.0.stderr.take().unwrap()), Pipe::Errors)];
        for (pipe, kind) in pipes {
            let send = send.clone();
            thread::spawn(move || read_lines(pipe, |line| send.send((line, kind)).is_ok()));
        }
        drop(send);
        let mut deadline = limit.map(|limit| Instant::now() + limit);
        let mut exited: Option<(ExitStatus, Instant)> = None;
        let mut checked = Instant::now();
        loop {
            if self.stopped() {
                return Ok(Ended::Stopped);
            }
            if deadline.is_some_and(|deadline| Instant::now() > deadline) {
                return Ok(Ended::TimedOut);
            }
            match lines.recv_timeout(Duration::from_millis(20)) {
                Ok((line, kind)) => {
                    if on_line(line, kind) {
                        deadline = limit.map(|limit| Instant::now() + limit);
                    }
                }
                Err(RecvTimeoutError::Disconnected) => {
                    if let Some(status) = child.0.try_wait()? {
                        return Ok(Ended::Exited(status));
                    }
                    thread::sleep(Duration::from_millis(5));
                }
                Err(RecvTimeoutError::Timeout) => {}
            }
            // Also while lines keep coming, because something it started may never stop printing.
            if checked.elapsed() < Duration::from_millis(20) {
                continue;
            }
            checked = Instant::now();
            if exited.is_none() {
                exited = child.0.try_wait()?.map(|status| (status, Instant::now()));
            }
            if let Some((status, at)) = exited
                && at.elapsed() > Duration::from_millis(300)
            {
                return Ok(Ended::Exited(status));
            }
        }
    }

    fn python_tests(&self, python: &Path) -> io::Result<String> {
        let (scratch, marker) = (self.scratch()?, marker());
        let script = scratch.0.join("run_tests.py");
        fs::write(&script, include_str!("run_tests.py"))?;
        let (mut running, mut loose, mut count, mut finished) = (None::<(String, Option<Origin>)>, String::new(), 0, false);
        // What a test that takes long had printed by then. Its result has all of it.
        let mut early = String::new();
        let mut command = self.command(python);
        // That variable would leave out assertions.
        command.env("EDITOR_TEST_LIMIT", self.tools.limit.as_secs_f64().to_string());
        command.env_remove("PYTHONOPTIMIZE").arg("-u").arg(&script).arg(&self.file).arg(&marker).args(&self.other);
        (self.send)(Event::Progress("Loading".into()));
        let ended = self.watch(&mut command, Some(self.tools.limit), |line, _| {
            let Some(event) = event(&line, &marker) else {
                keep(&mut loose, &line);
                return false;
            };
            let name = event["name"].as_str().unwrap_or("").to_string();
            let number = |value: &Value| value.as_u64().map(|number| number as usize);
            let body = number(&event["source"][1]).zip(number(&event["source"][2]));
            let origin = event["source"][0].as_str().map(PathBuf::from).zip(body);
            match event["event"].as_str() {
                Some("start") => {
                    (self.send)(Event::Progress(name.clone()));
                    running = Some((name, origin));
                }
                Some("result") => {
                    running = None;
                    count += 1;
                    early.clear();
                    let printed = std::mem::take(&mut loose);
                    self.report(self.result(name, &event, printed), origin, number(&event["at"]));
                }
                // It doesn't get more time for this.
                Some("printed") => {
                    early = event["output"].as_str().unwrap_or("").to_string();
                    return false;
                }
                // Never let a lost result look like success.
                Some("end") => finished = running.is_none() && event["results"].as_u64() == Some(count),
                _ => {}
            }
            true
        })?;
        let (name, origin) = running.unwrap_or_else(|| ("Loading the file".into(), None));
        let loose = early + &loose;
        match ended {
            Ended::Stopped => {}
            Ended::TimedOut => {
                let message = self.too_slow();
                self.report(failed(name, message, self.tools.limit, loose), origin, None);
                return Ok("Later tests weren't run, because this one didn't finish".into());
            }
            Ended::Exited(_) if finished => {}
            Ended::Exited(status) => {
                let message = if status.success() { "Its result was lost".into() } else { describe(status) };
                self.report(failed(name, message, Duration::ZERO, loose), origin, None);
                return Ok("Later tests may not have run, because Python stopped early".into());
            }
        }
        Ok(if count == 0 { "No tests were found".into() } else { String::new() })
    }

    fn too_slow(&self) -> String {
        format!("Took longer than {} seconds, so it was stopped. Is there an endless loop, or a faster way?", self.tools.limit.as_secs_f32())
    }

    fn result(&self, name: String, event: &Value, printed: String) -> TestResult {
        let text = |key: &str| event[key].as_str().map(str::to_string);
        let mut output = text("output").unwrap_or_default();
        keep(&mut output, &printed);
        TestResult {
            name,
            status: match event["status"].as_str() {
                Some("passed") => Status::Passed,
                Some("skipped") => Status::Skipped,
                _ => Status::Failed,
            },
            millis: event["millis"].as_f64().unwrap_or(0.),
            message: text("message").unwrap_or_default(),
            sides: text("left").zip(text("right")),
            place: event["line"].as_u64().map(|line| {
                (text("file").map_or_else(|| self.file.clone(), |file| tidy(file.into())), line as usize)
            }),
            code: String::new(),
            output: output.trim_end().to_string(),
        }
    }

    /// Runs a whole file that has no tests, and reports it as if it were one.
    fn program(&self, command: &mut Command) -> io::Result<String> {
        self.program_marked(command, &marker())?;
        Ok("This file has no tests, so it was run as a program".into())
    }

    fn program_marked(&self, command: &mut Command, marker: &str) -> io::Result<()> {
        let name = self.file.file_name().unwrap_or_default().to_string_lossy().into_owned();
        // A program may be meant to run for a long time, so only you can stop it.
        if let Some(result) = self.one(name, command, None, marker, None)? {
            self.report(result.0, None, None);
        }
        Ok(())
    }

    /// Runs one process as one test. `None` if it was stopped. Also returns the line in
    /// the test that led to a crash, if the memory checker listed it.
    fn one(&self, name: String, command: &mut Command, limit: Option<Duration>, marker: &str, origin: Option<&Origin>) -> io::Result<Option<(TestResult, Option<usize>)>> {
        (self.send)(Event::Progress(name.clone()));
        let (started, mut output, mut problem) = (Instant::now(), String::new(), None);
        // Also apart, because lines from the two can arrive in any order.
        let (mut printed, mut errors) = (String::new(), String::new());
        let program = PathBuf::from(command.get_program());
        let names = if cfg!(target_os = "macos") { "symbolize=0" } else { "symbolize=1" };
        // On Linux, it also looks for memory that's never freed, which is fine in a practice answer.
        let leaks = if cfg!(target_os = "macos") { "" } else { ":detect_leaks=0" };
        command.env("ASAN_OPTIONS", format!("{names}{leaks}")).env("UBSAN_OPTIONS", format!("{names}:print_stacktrace=1"));
        let ended = self.watch(command.env("EDITOR_TEST_MARKER", marker), limit, |line, kind| {
            match event(&line, marker) {
                Some(event) => problem = Some(event),
                None => {
                    keep(&mut output, &line);
                    keep(if kind == Pipe::Output { &mut printed } else { &mut errors }, &line);
                }
            }
            false
        })?;
        let status = match ended {
            Ended::Stopped => return Ok(None),
            Ended::TimedOut => return Ok(Some((failed(name, self.too_slow(), started.elapsed(), output), None))),
            Ended::Exited(status) => status,
        };
        let took = started.elapsed();
        let millis = took.as_secs_f64() * 1000.;
        if let Some(problem) = problem {
            return Ok(Some((TestResult { millis, ..self.result(name, &problem, output) }, None)));
        }
        // Only tests have an origin. A program is fine if it says so itself.
        if status.code() == Some(if origin.is_some() { FINISHED } else { 0 }) {
            let output = output.trim_end().to_string();
            return Ok(Some((TestResult { name, status: Status::Passed, millis, message: String::new(), sides: None, place: None, code: String::new(), output }, None)));
        }
        // Looking them up can be slow. Other problems come with their place, so then they only
        // matter for tests that are too long to show completely.
        let needed = errors.contains("ERROR: AddressSanitizer: ") || origin.is_some_and(|(_, (first, last))| last - first >= MOST);
        let calls = if needed { self.calls(&errors, &program) } else { vec![] };
        let (message, place) = self.explain(&errors, &calls).or_else(|| self.explain(&output, &calls)).unwrap_or_else(|| {
            let early = origin.is_some() && status.success();
            (if early { "It stopped before the test had finished. Does something call exit()?".into() } else { describe(status) }, None)
        });
        let at = origin.and_then(|(file, (first, last))| {
            let place = mentions(file)?;
            let mut lines = calls.iter().filter_map(|line| place.captures(line)?[2].parse().ok());
            // Not a helper in the same file.
            lines.find(|line| (first..=last).contains(&line))
        });
        // The memory checker's own report says nothing more that's useful to read. What your
        // code printed does.
        if let Some(at) = errors.find("ERROR: AddressSanitizer: ").or_else(|| errors.find("runtime error: ")) {
            errors.truncate(errors[..at].rfind('\n').map_or(0, |at| at + 1));
            errors.truncate(errors.trim_end_matches(['=', '\n']).len());
            output = printed + &errors;
        }
        Ok(Some((TestResult { place, ..failed(name, message, took, output) }, at)))
    }

    /// The calls that led to a crash, with their files and lines, the last one first.
    fn calls(&self, errors: &str, program: &Path) -> Vec<String> {
        static CALL: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"^\s*#\d+ 0x[0-9a-f]+ ").unwrap());
        let is_call = |line: &&str| CALL.is_match(line);
        // Your code may have printed anything before it. Other lists can follow, such as where
        // memory was allocated.
        let report = errors.find("ERROR: AddressSanitizer: ").or_else(|| errors.find("runtime error: ")).map_or("", |at| &errors[at..]);
        let calls: Vec<&str> = report.lines().skip_while(|line| !is_call(line)).take_while(is_call).collect();
        if !cfg!(target_os = "macos") {
            return calls.into_iter().map(str::to_string).collect();
        }
        // The compiler puts small functions inside the ones that call them. Depending on the
        // version of Xcode, the memory checker leaves those out, so ask for them directly.
        static PLACE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"/([^/]+):(\w+)\+(0x[0-9a-f]+)\)").unwrap());
        let name = program.file_name().unwrap_or_default().to_string_lossy();
        let found: Vec<_> = calls.iter().filter_map(|line| PLACE.captures(line)).filter(|found| found[1] == *name).collect();
        let mut lines = vec![];
        if let Some(first) = found.first() {
            let mut command = self.command("/usr/bin/atos");
            command.args(["-i", "-fullPath", "-arch", &first[2], "-o"]).arg(program).args(found.iter().map(|found| &found[3]));
            // It's quick, unless the computer is very busy. Without it, the message still helps.
            let _ = self.watch(&mut command, Some(Duration::from_secs(30)), |line, _| {
                lines.push(line);
                true
            });
        }
        lines
    }

    /// Finds the reason in what a crashed program printed.
    fn explain(&self, output: &str, calls: &[String]) -> Option<(String, Option<(PathBuf, usize)>)> {
        let mut files = vec![];
        for file in [Some(self.file.clone()), tested_file(&self.file)].into_iter().flatten() {
            files.push((mentions(&file)?, file));
        }
        // The last place in this text that's in either file.
        let line_in = |text: &str| {
            let found = files.iter().filter_map(|(place, file)| {
                let found = place.captures_iter(text).last()?;
                // The longest name, if one ends like the other.
                Some(((found.get(0)?.end(), found[1].len()), file.clone(), found[2].parse().ok()?))
            });
            found.max_by_key(|(at, ..)| *at).map(|(_, file, line)| (file, line))
        };
        if let Some(line) = output.lines().find(|line| line.contains("runtime error: ")) {
            let message = line.split_once("runtime error: ")?.1;
            let unfinished = message.starts_with("execution reached the end of a value-returning function");
            return Some((if unfinished { "The function ended without returning anything" } else { message }.to_string(), line_in(line)));
        }
        if let Some((_, error)) = output.split_once("ERROR: AddressSanitizer: ") {
            let name = error.split_whitespace().next()?;
            let message = match name {
                "heap-buffer-overflow" | "stack-buffer-overflow" | "global-buffer-overflow" | "container-overflow" => {
                    "Read or wrote outside an array or container"
                }
                "heap-use-after-free" => "Used memory after it was freed",
                "stack-use-after-return" | "stack-use-after-scope" => "Used a local variable that no longer exists",
                "stack-overflow" => "Ran out of stack space. Does a function keep calling itself?",
                "attempting" => "Freed the same memory twice, or memory that wasn't allocated",
                "SEGV" => "Used an invalid pointer, such as nullptr",
                name => name,
            };
            // The first mention in the stack is where it happened.
            let first = calls.iter().find_map(|line| line_in(line));
            return Some((message.to_string(), first));
        }
        // Python: the last line is the error, and the last place in this file is where.
        if output.contains("Traceback (most recent call last)") || output.contains("SyntaxError") {
            let last = output.lines().rev().find(|line| !line.trim().is_empty() && !line.starts_with(' '))?;
            return Some((last.to_string(), line_in(output)));
        }
        let assertion = output.lines().rev().find(|line| line.starts_with("Assertion failed: "))?;
        static LINE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"line (\d+)\.$").unwrap());
        let line = LINE.captures(assertion).and_then(|found| found[1].parse().ok());
        Some((assertion.to_string(), line.map(|line| (self.file.clone(), line))))
    }

    /// Whether the file has tests, not counting those that an #if leaves out. In a program, and in a
    /// file next to yours, they only count if they can be called.
    fn has_tests_to_run(&self, other: bool) -> bool {
        let (compiler, extension) = match kind(&self.file) {
            Some(Kind::C) => (&self.tools.c, "c"),
            Some(Kind::Cpp) => (&self.tools.cpp, "cpp"),
            _ => return has_tests(&self.file),
        };
        let look = |compiler: &PathBuf| self.look(compiler, extension, &self.scratch().ok()?.0, &self.files_with_tests()).ok()?;
        let seen = compiler.as_ref().and_then(look);
        let found = seen.as_ref().map_or_else(|| has_tests(&self.file), |(tests, ..)| {
            let tests = &tests[0];
            // With macros and a main of its own, it's run as a program.
            !tests.names.is_empty() && (other || !tests.has_own_checks()) || !other && !tests.main && !tests.is_empty()
        });
        self.seen.replace(seen);
        found
    }

    /// This file, and the one it's for if that one's tests run too.
    fn files_with_tests(&self) -> Vec<PathBuf> {
        iter::once(&self.file).chain(&self.other).cloned().collect()
    }

    /// What the compiler sees in each file. `None` if stopped.
    fn look(&self, compiler: &Path, extension: &str, scratch: &Path, files: &[PathBuf]) -> io::Result<Option<Seen>> {
        // Tests in the other file can only be called if it's included.
        let included = c_tests(self.text(&self.file)).includes;
        let folder = self.file.parent().unwrap_or(Path::new("/"));
        let names = |name: &String, file: &PathBuf| Path::new(name).file_name() == file.file_name() || tidy(folder.join(name)) == tidy(file.clone());
        let is_there = |file: &PathBuf| *file == self.file || included.iter().any(|name| names(name, file));
        let written: Vec<CTests> = files.iter().map(|file| if is_there(file) { c_tests(self.text(file)) } else { CTests::default() }).collect();
        if !self.can_hide_tests(files) {
            return Ok(Some((written, vec![], true)));
        }
        let source = scratch.join(format!("run.{extension}"));
        fs::write(scratch.join("assert.h"), ASSERT)?;
        fs::write(&source, format!("{}#include \"{}\"\n", before_tests(extension == "cpp"), self.file.display()))?;
        let Some((worked, texts, main)) = self.preprocessed(compiler, extension, scratch, &source, files)? else { return Ok(None) };
        if !worked || texts[0].is_none() {
            // Compiling will say what's wrong.
            return Ok(Some((written, vec![], false)));
        }
        let mut read: Vec<CTests> = texts.iter().map(|text| c_tests(text.as_deref().unwrap_or(""))).collect();
        read[0].main |= main;
        let mut left_out = vec![];
        for (((mut written, there), file), text) in written.into_iter().zip(&mut read).zip(files).zip(&texts) {
            if text.is_some() && !is_there(file) {
                // A macro in a header can have its name.
                written = c_tests(self.text(file));
            }
            if written.renumbered && text.is_some() {
                // What the compiler says about its lines can't be matched with them.
                *there = written;
                continue;
            }
            // By their place, because another part of an #if can have one with the same name.
            let short = |name: &str| name.rsplit("::").next().unwrap_or("").to_string();
            there.by_macro = there.names.iter().zip(&there.heads).map(|(name, line)| !written.spelled.contains(&(short(name), *line))).collect();
            // The same test in what's written: by its place, or by its name if no other one has it. A
            // macro can make the namespace that it's in.
            let short_names = [&written.names, &there.names].map(|names| names.iter().map(|name| short(name)).collect::<Vec<_>>());
            let only = |name: &String| short_names.iter().all(|names| names.iter().filter(|other| *other == name).count() == 1);
            let same: Vec<Option<usize>> = (there.starts.iter().zip(&short_names[1]).zip(&there.by_macro))
                .map(|((start, name), by_macro)| {
                    let by_name = || short_names[0].iter().position(|other| other == name && only(name) && !by_macro);
                    written.starts.iter().position(|line| line == start).or_else(by_name)
                })
                .collect();
            // The compiler puts all of a macro's call on its first line, and what's after it too. So
            // where a test ends is taken from what's written, unless that's in the next one.
            for (number, start) in there.starts.iter().enumerate() {
                let same = same[number].map(|number| written.bodies[number]);
                let next = there.starts.get(number + 1).copied().unwrap_or(usize::MAX);
                let body = same.or_else(|| lines_from(self.text(file), *start));
                if let Some(body) = body.filter(|body| body.1 >= there.bodies[number].1 && body.1 <= next) {
                    there.bodies[number] = body;
                }
            }
            let left = written.names.iter().enumerate().filter(|(number, _)| !same.contains(&Some(*number)) && !there.starts.contains(&written.starts[*number]));
            left_out.extend(left.map(|(_, name)| name.clone()));
        }
        Ok(Some((read, left_out, true)))
    }

    fn compiled(&self, compiler: &Path, extension: &str) -> io::Result<String> {
        let (scratch, marker) = (self.scratch()?, marker());
        let (source, program) = (scratch.0.join(format!("run.{extension}")), scratch.0.join("run"));
        let path = self.file.to_string_lossy();
        if path.contains(['"', '\n', '\\']) {
            return Err(io::Error::other("The file's path contains characters that the compiler can't handle"));
        }
        fs::write(scratch.0.join("assert.h"), ASSERT)?;
        let files = self.files_with_tests();
        let seen = self.seen.take();
        let seen = if seen.is_some() { seen } else { self.look(compiler, extension, &scratch.0, &files)? };
        let Some((read, left_out, _)) = seen else { return Ok(String::new()) };
        let own_checks = read[0].has_own_checks();
        // Not the main of the file that these tests are for.
        let (mut found, mut origins) = (CTests { main: read[0].main, ..Default::default() }, Vec::<Origin>::new());
        for (file, more) in files.iter().zip(read) {
            // An answer with its own checks can only be judged by running the answer itself.
            let skip = *file != self.file && more.has_own_checks();
            for (number, (name, body)) in more.names.into_iter().zip(more.bodies).enumerate() {
                if !skip || !more.by_macro[number] {
                    found.names.push(name);
                    origins.push((file.clone(), body));
                }
            }
            found.unusable.extend(more.unusable);
            found.unclear.extend(more.unclear);
        }
        let tests = !found.is_empty() || !left_out.is_empty();
        // A program can have a function that only looks like a test.
        let is_program = found.names.is_empty() && (found.main || !tests) || own_checks;
        let code = if !is_program && found.names.is_empty() {
            // Nothing to run, but it can still have a mistake in it.
            format!("{}#include \"{path}\"\n{AFTER_TESTS}int main(void) {{ return 0; }}\n", before_tests(extension == "cpp"))
        } else {
            wrapper(&path, if is_program { &[] } else { &found.names }, extension == "cpp")
        };
        fs::write(&source, code)?;

        (self.send)(Event::Progress("Compiling".into()));
        let mut command = self.command(compiler);
        command
            .args(["-g", "-w", "-fno-omit-frame-pointer", "-fno-color-diagnostics"])
            .arg("-fno-sanitize-recover=all")
            .args((!is_program).then_some(IN_TESTS))
            .args(self.language_flags(extension, &scratch.0))
            // Room for deep recursion, which is often a good answer. Without it, there's 8 MB.
            .args(cfg!(target_os = "macos").then_some("-Wl,-stack_size,0x10000000"))
            .arg(&source)
            .arg("-o")
            .arg(&program);
        let mut log = String::new();
        let ended = self.watch(&mut command, None, |line, _| {
            keep(&mut log, &line);
            false
        })?;
        match ended {
            Ended::Exited(status) if status.success() => {}
            Ended::Exited(_) => {
                self.compile_errors(&log);
                return Ok("It doesn't compile yet".into());
            }
            _ => return Ok(String::new()),
        }
        if is_program {
            self.program_marked(&mut self.command(&program), &marker)?;
            found.names.clear();
        }
        let note = match (is_program, tests) {
            _ if own_checks => "This file makes its tests with macros and has a main, so it was run as a program",
            (false, _) => "",
            (true, false) => "This file has no tests, so it was run as a program",
            (true, true) => "None of this file's tests can be called, so it was run as a program",
        };
        // One process per test, so a crash in one doesn't hide the others.
        for (name, origin) in found.names.into_iter().zip(origins) {
            let result = self.one(name.clone(), self.command(&program).arg(&name), Some(self.tools.limit), &marker, Some(&origin))?;
            let Some(result) = result else { break };
            self.report(result.0, Some(origin), result.1);
        }
        let left_out = left_out.into_iter().map(|name| ("Not run, because an #if leaves it out".to_string(), name));
        let unusable = found.unusable.into_iter().map(|name| (format!("Not run, because only tests written as void {name}() can be"), name));
        let unclear = found.unclear.into_iter().map(|name| ("Not run, because the braces before it don't match up. If one is in an #if or a macro, put its partner there too".to_string(), name));
        for (message, name) in left_out.chain(unusable).chain(unclear) {
            self.report(TestResult { status: Status::Skipped, ..failed(name, message, Duration::ZERO, String::new()) }, None, None);
        }
        Ok(note.into())
    }

    /// Whether the compiler can see other tests than what's written. Asking it takes a moment, so
    /// that's only done if there's something that it could do that with.
    fn can_hide_tests(&self, files: &[PathBuf]) -> bool {
        let known: Vec<PathBuf> = files.iter().cloned().chain(tested_file(&self.file)).map(tidy).collect();
        let hides = |file: &PathBuf| {
            let tests = c_tests(&fs::read_to_string(file).unwrap_or_default());
            let folder = file.parent().unwrap_or(Path::new("/"));
            tests.depends || tests.includes.iter().any(|name| !known.contains(&tidy(folder.join(name))))
        };
        // Another file with options can have any of them, so then it's left at what's written.
        if self.project_flags().iter().any(|flag| flag.starts_with('@')) {
            return false;
        }
        let plain = |flag: &String| flag.starts_with("-std=") || flag.starts_with("-W") && !flag.contains(',');
        // The first two only say which folder they're for.
        !self.project_flags().iter().skip(2).all(plain) || known.iter().any(hides)
    }

    /// What decides how the file is read.
    fn language_flags(&self, extension: &str, scratch: &Path) -> Vec<OsString> {
        let mut flags: Vec<OsString> = vec![if extension == "cpp" { "-std=c++20" } else { "-std=c17" }.into()];
        flags.extend(["-O1", "-fsanitize=address,undefined"].map(OsString::from));
        flags.extend(self.project_flags().into_iter().map(OsString::from));
        flags.extend(["-I".into(), scratch.into(), "-iquote".into(), self.file.parent().unwrap_or(Path::new("/")).into()]);
        flags
    }

    /// Whether it worked, and what the compiler sees of each file that's included, with everything on
    /// the line where it was. Only the compiler knows for sure which parts of an #if are there.
    /// `None` if stopped.
    fn preprocessed(&self, compiler: &Path, extension: &str, scratch: &Path, source: &Path, files: &[PathBuf]) -> io::Result<Option<Preprocessed>> {
        static PLACE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r#"^# (\d+) "(.*)"([ \d]*)$"#).unwrap());
        let mut lines: Vec<Vec<String>> = vec![vec![]; files.len()];
        let mut included = vec![false; files.len()];
        // What's in the project's own headers, and whether this file is what they're for.
        let (mut headers, mut in_header, mut for_this) = (String::new(), false, false);
        let files: Vec<(PathBuf, bool)> = files.iter().map(|file| (tidy(file.clone()), c_tests(self.text(file)).renumbered)).collect();
        // The file and the line that the next one belongs to.
        let mut at: Option<(usize, usize)> = None;
        // How the text in R"(...)" that hasn't ended yet will. The compiler prints it as it is, but
        // counts all of it as one line.
        let mut raw: Option<String> = None;
        let mut command = self.command(compiler);
        command.arg(IN_TESTS).args(flags_for_looking(self.language_flags(extension, scratch))).args(["-E", "-w", "-o", "-"]).arg(source);
        let ended = self.watch(&mut command, None, |text, kind| {
            if kind != Pipe::Output {
            } else if let Some(place) = PLACE.captures(&text).filter(|_| raw.is_none()) {
                let path = tidy(unescaped(&place[2]));
                if can_run(&path) {
                    for_this = path == files[0].0;
                }
                in_header = for_this && !can_run(&path) && !place[3].contains('3');
                let file = files.iter().position(|(file, _)| *file == path);
                if let Some(file) = file {
                    included[file] = true;
                }
                at = file.filter(|file| !files[*file].1).zip(place[1].parse().ok());
            } else if raw.is_none() && text.starts_with('#') {
                // A pragma from a macro, and the rest of its line comes in one of its own.
                if let Some((_, line)) = &mut at {
                    *line += 1;
                }
            } else if let Some((file, line)) = &mut at {
                let lines = &mut lines[*file];
                lines.resize(lines.len().max(*line), String::new());
                if raw.is_some() {
                    // It's another line, so the two can't make a new end together.
                    lines[*line - 1].push(' ');
                }
                lines[*line - 1] += &text;
                raw = open_raw(&text, raw.take());
                if raw.is_none() {
                    *line += 1;
                }
            } else {
                if in_header {
                    headers += &text;
                    headers.push('\n');
                }
                raw = open_raw(&text, raw.take());
            }
            false
        })?;
        let Ended::Exited(status) = ended else { return Ok(None) };
        let texts = lines.into_iter().zip(included).map(|(lines, included)| included.then(|| lines.join("\n").replace(YOUR_MAIN, "main") + "\n"));
        Ok(Some((status.success(), texts.collect(), c_tests(&headers.replace(YOUR_MAIN, "main")).main)))
    }

    /// Options from the nearest `compile_flags.txt`, which clangd uses too.
    fn project_flags(&self) -> Vec<String> {
        let found = self.file.ancestors().skip(1).find_map(|folder| {
            Some((folder, fs::read_to_string(folder.join("compile_flags.txt")).ok()?))
        });
        let Some((folder, flags)) = found else { return vec![] };
        // Paths in it are relative to where it is.
        let mut all = vec!["-working-directory".to_string(), folder.to_string_lossy().into_owned()];
        all.extend(flags.lines().map(str::trim).filter(|flag| !flag.is_empty()).map(str::to_string));
        all
    }

    fn compile_errors(&self, log: &str) {
        static ERROR: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"^(.+?):(\d+):\d+: (?:fatal )?error: (.+)$").unwrap());
        // Where your code led to an error inside a header, such as one of the standard library.
        static CAUSE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"^(.+?):(\d+):\d+: note: (?:in instantiation|while |.*requested here$|expanded from ).*$").unwrap());
        let place = |found: &regex::Captures| (tidy(PathBuf::from(&found[1])), found[2].parse().unwrap_or(1));
        // The compiler's headers, and the `assert` that the tests use, aren't yours.
        let is_yours = |file: &Path| {
            let path = file.to_string_lossy();
            !path.contains("/usr/include/") && !path.contains("/lib/clang/") && !file.ends_with("assert.h")
        };
        let mut errors: Vec<((PathBuf, usize), String, Option<bool>)> = vec![];
        for line in log.lines() {
            if let Some(found) = ERROR.captures(line) {
                let place = place(&found);
                let elsewhere = (!is_yours(&place.0)).then_some(false);
                errors.push((place, found[3].to_string(), elsewhere));
            } else if let Some((there, _, moved @ Some(false))) = errors.last_mut()
                && let Some(cause) = CAUSE.captures(line).map(|found| place(&found)).filter(|cause| is_yours(&cause.0))
            {
                (*there, *moved) = (cause, Some(true));
            }
        }
        let any = !errors.is_empty();
        // What follows in the headers comes from the same mistake, and doesn't always say so.
        if errors.iter().any(|(.., moved)| *moved != Some(false)) {
            errors.retain(|(.., moved)| *moved != Some(false));
        }
        // One line of yours can lead to several errors in there. The first says the most.
        let mut led = vec![];
        errors.retain(|(place, _, moved)| {
            let again = *moved == Some(true) && led.contains(place);
            led.push(place.clone());
            !again
        });
        for (place, message, _) in errors.into_iter().take(20) {
            self.report(TestResult { place: Some(place), ..failed("Compiler error".into(), message, Duration::ZERO, String::new()) }, None, None);
        }
        if !any {
            let message = if log.contains("_main\"") || log.contains("undefined reference to `main'") {
                "There's nothing to run: add a main function, or a test such as void test_example()"
            } else {
                "The compiler reported a problem"
            };
            self.report(failed("Compiler error".into(), message.into(), Duration::ZERO, log.to_string()), None, None);
        }
    }
}

/// For assert.h. It's an option, because the project's options can include that before anything else.
const IN_TESTS: &str = "-DEDITOR_TEST_RUN";
pub const ASSERT: &str = include_str!("cpp/assert.h");
/// What a `main` of yours is called while tests run, because there can only be one.
const YOUR_MAIN: &str = "editor_test_your_main";
/// Sends printed text on line by line, or a crash would lose it.
const PRINTING: &str = "#include <stdio.h>\n__attribute__((constructor)) static void editor_test_print(void) { setvbuf(stdout, NULL, _IOLBF, 1 << 16); }\n";

/// Everything that comes before a file with tests. An #if in it can depend on that.
fn before_tests(cpp: bool) -> String {
    let headers = if cpp { "#include <exception>\n#include <cstring>\n#include <assert.h>\n" } else { "" };
    format!("{PRINTING}{headers}#define main {YOUR_MAIN}\n")
}

/// Your file can have changed what these mean.
const AFTER_TESTS: &str = "#undef main\n#undef int\n";

/// The program that's compiled: your file, plus a `main` that runs one test by name.
fn wrapper(path: &str, tests: &[String], cpp: bool) -> String {
    if tests.is_empty() {
        return format!("{PRINTING}#include \"{path}\"\n");
    }
    let start = before_tests(cpp);
    let calls: String =
        tests.iter().map(|name| format!("    if (!strcmp(argv[1], \"{name}\")) {{ {name}(); return {FINISHED}; }}\n")).collect();
    let main = format!("int main(int argc, char** argv) {{\n    if (argc < 2) return 2;\n{calls}    return 2;\n}}\n");
    if !cpp {
        return format!("{start}#include \"{path}\"\n{AFTER_TESTS}#include <string.h>\n{main}");
    }
    // Uncaught exceptions would otherwise only say "abort".
    let main = main.replace("int main(", "static int editor_test_run(");
    format!(
        "{start}#include \"{path}\"\n{AFTER_TESTS}{main}\
         int main(int argc, char** argv) {{\n\
         #if __cplusplus >= 202002L\n    try {{ return editor_test_run(argc, argv); }}\n\
         \x20   catch (const std::exception& error) {{ editor_test::begin(); editor_test::report(std::string(\"Uncaught exception: \") + error.what(), nullptr, 0); }}\n\
         \x20   catch (...) {{ editor_test::begin(); editor_test::report(\"Uncaught exception\", nullptr, 0); }}\n    return 1;\n\
         #else\n    return editor_test_run(argc, argv);\n#endif\n}}\n"
    )
}

/// Marks our own lines, so nothing a test prints can be mistaken for one.
fn marker() -> String {
    static NEXT: AtomicU64 = AtomicU64::new(0);
    let time = std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map_or(0, |time| time.as_nanos());
    format!("@@editor-{:x}-{time:x}-{}@@", std::process::id(), NEXT.fetch_add(1, Ordering::Relaxed))
}

fn event(line: &str, marker: &str) -> Option<Value> {
    serde_json::from_str(line.strip_prefix(marker)?).ok()
}

/// Adds a line of output, up to a limit.
fn keep(output: &mut String, line: &str) {
    if output.len() < MAX_OUTPUT && !(line.is_empty() && output.is_empty()) {
        output.push_str(line);
        output.push('\n');
        if output.len() >= MAX_OUTPUT {
            output.push_str("… (the rest was left out)\n");
        }
    }
}

fn failed(name: String, message: String, time: Duration, output: String) -> TestResult {
    TestResult {
        name,
        status: Status::Failed,
        millis: time.as_secs_f64() * 1000.,
        message,
        sides: None,
        place: None,
        code: String::new(),
        output: output.trim_end().to_string(),
    }
}

fn describe(status: ExitStatus) -> String {
    match (status.signal(), status.code()) {
        (Some(6), _) => "It stopped itself (abort)".into(),
        (Some(8), _) => "Impossible arithmetic, such as dividing by zero".into(),
        (Some(10 | 11), _) => "It crashed by using an invalid pointer".into(),
        (Some(signal), _) => format!("It was stopped by signal {signal}"),
        (_, Some(code)) => format!("It ended with exit code {code}"),
        _ => "It failed".into(),
    }
}

fn read_lines(mut pipe: impl Read, mut send: impl FnMut(String) -> bool) {
    let (mut buffer, mut line) = ([0; 8192], Vec::new());
    while let Ok(count) = pipe.read(&mut buffer) {
        if count == 0 {
            break;
        }
        for byte in &buffer[..count] {
            // Split extremely long lines, so they can't use up all memory.
            if *byte == b'\n' || line.len() > MAX_LINE {
                if !send(String::from_utf8_lossy(&line).trim_end_matches('\r').to_string()) {
                    return;
                }
                line.clear();
            }
            if *byte != b'\n' {
                line.push(*byte);
            }
        }
    }
    if !line.is_empty() {
        send(String::from_utf8_lossy(&line).into_owned());
    }
}

/// A process and everything it started. All of it is stopped when this is dropped.
struct Group(Child, Arc<State>);

impl Drop for Group {
    fn drop(&mut self) {
        // Locked, so nothing else can stop a group with this number once it's gone.
        let mut now = self.1.now.lock().unwrap();
        kill_group(self.0.id() as i32);
        let _ = self.0.wait();
        now.group = None;
    }
}

fn kill_group(group: i32) {
    unsafe extern "C" {
        fn kill(pid: i32, signal: i32) -> i32;
    }
    // SAFETY: a plain system call. The number still belongs to the same group, because that
    // exists until everything in it is gone or its first process has been waited for.
    unsafe { kill(-group, 9) };
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn finds_c_tests() {
        let found = c_tests(
            "#include <x>\n#define T(x) \\\n  void test_macro() {\nvoid test_declared();\n// void test_comment() {\n/* void test_block() { */\n\
             void test_a() { if (x) { f(\"}\"); } char c = '}'; int n = 1'000; }\n  static void\ntest_b(void)\n{ auto s = R\"x( } )\" )x\"; }\n\
             namespace { void test_c() noexcept { } }\nnamespace a::b { namespace c { void test_d() {} } }\nextern \"C\" { void test_e() {} }\n\
             struct S { void test_method() {} };\nbool test_bool() { return true; }\nvoid test_with(int x) {}\nvoid tested(int x) {}\n\
             int main() { test_a(); if (test_bool()) { } }\nvoid test_last() {}\n",
        );
        assert_eq!(found.names, ["test_a", "test_b", "test_c", "a::b::c::test_d", "test_e", "test_last"]);
        assert_eq!(found.unusable, ["test_bool", "test_with"]);
    }

    /// Not by reading the conditions: every part of an #if starts where the first one did.
    #[test]
    fn finds_c_tests_around_conditions() {
        let names = |text: &str| { let found = c_tests(text); (found.names, found.unusable, found.unclear) };
        let found = |names: &[&str]| (names.iter().map(|name| name.to_string()).collect::<Vec<_>>(), Vec::<String>::new(), Vec::<String>::new());
        let after = "\nvoid test_z() {}\n";
        for (text, wanted) in [
            // Both parts open a brace, or close one, or neither does.
            ("void f() {\n#ifdef A\nif (1) {\n#elif B\nif (2) {\n#else\n{\n#endif\n}\n}", &["test_z"][..]),
            ("void f() {\n#ifdef A\n}\n#else\n}\n#endif", &["test_z"]),
            ("void test_a() {\n#ifdef A\n}\n#else\n}\n#endif", &["test_a", "test_z"]),
            ("void test_a()\n#ifdef A\nnoexcept\n#else\n#endif\n{}", &["test_a", "test_z"]),
            ("#ifdef A\nvoid f(int a) {\n#else\nvoid f() {\n#ifdef B\nif (1) {\n#else\nif (2) {\n#endif\n}\n#endif\n}", &["test_z"]),
            // Only one part counts, and it's not always the first.
            ("void f() {\n#if 0\nif (1) {{\n#else\nif (2) {\n#endif\n}\n}", &["test_z"]),
            ("void f() {\n#if 1\nif (1) {\n#else\nif (2) {{\n#endif\n}\n}", &["test_z"]),
            // The same condition twice.
            ("#ifdef __cplusplus\nextern \"C\" {\n#endif\nvoid test_a(void) {}\n#ifdef __cplusplus\n}\n#endif", &["test_a", "test_z"]),
            ("void f() {\n#ifdef A\nif (1) {\n#else\n;\n#endif\n#ifdef A\n}\n#else\n;\n#endif\n}", &["test_z"]),
            ("#ifdef A\nnamespace a {\n#else\nnamespace a::inline b {\n#endif\n}", &["test_z"]),
            // Members aren't tests.
            ("template <class T> struct alignas(8) S : T { void test_a() {} };\nvoid f() { union U { void test_b() {} }; }", &["test_z"]),
        ] {
            assert_eq!(names(&(text.to_string() + after)), found(wanted), "{text}");
        }
        // The bodies still belong to the right names.
        let text = "#ifdef A\nvoid test_a() {\n#else\nvoid test_b() {\n#endif\n  x;\n}\nvoid test_c() {\n  y;\n}\n";
        assert_eq!((c_tests(text).names.len(), c_tests(text).bodies[2]), (3, (9, 9)));
        // Not sure, so it says so.
        let unclear = |text: &str| c_tests(text).unclear;
        assert_eq!(unclear("struct S {\n#ifdef A\nvoid f() {\n#endif\n#ifndef A\nvoid f(int) {\n#endif\n}\n};\nvoid test_a() {}\n"), ["test_a"]);
        for space in ["a SOMETHING(b)", "a SOMETHING"] {
            assert_eq!(unclear(&format!("namespace {space} {{\nvoid testA() {{}}\n}}\n")), ["testA"]);
        }
        assert_eq!(c_tests("void testA() requires true {}\nconstexpr void testB() {}\n").unusable, ["testA", "testB"]);
        // What's in a class is certain once everything around the class is closed.
        for class in ["struct S", "struct S : function<void()>, T<int(function<void()>)>", "template <class R, class... A> struct S<R(A...)>", "class a::S final : b::T"] {
            assert_eq!(names(&format!("{class} {{ void test() {{}} }};\nvoid f() {{ {{\n")), found(&[]), "{class}");
        }
        assert_eq!(unclear("void f(struct S s) { void test() {} }"), ["test"]);
        let templates = c_tests("template <class T> void test() {}\ntemplate <class T>\nrequires A<T> void testSize() {}\ntemplate <class T> void test_a() {}\nvoid f() { template <class T> void test() {} }\n");
        assert_eq!((templates.unusable, templates.unclear), (vec!["test_a".to_string()], vec![]));
    }

    #[test]
    fn finds_main_in_c() {
        for text in ["int main() {}", "main(argc, argv) {}", "extern \"C\" int main(void) {}", "auto main(int argc, char* argv[]) -> int {}", "int main() try {} catch (...) {}", "extern \"C\" { int main() {} }", "void f() { {\n}\nint main() {}"] {
            assert!(c_tests(text).main, "{text}");
        }
        for text in ["int main();", "int App::main() {}", "struct App { int main() {} };", "namespace a { int main() {} }", "int my_main() {}", "void f() { if (main()) {} }", "#if 0\nint main() {}\n#endif"] {
            assert!(!c_tests(text).main, "{text}");
        }
    }

    #[test]
    fn finds_files_in_what_was_printed() {
        let line = |file: &str, text: &str| mentions(Path::new(file)).unwrap().captures(text).map(|found| found[2].to_string());
        assert_eq!(line("sums.cpp", "f() (in run) (/x/tests/../sums.cpp:4)"), Some("4".into()));
        assert_eq!(line("sums.cpp", "f() (in run) (/x/tests/test_sums.cpp:4)"), None);
        // As it is, and garbled.
        for text in ["(/x/tests/test_解法.cpp:5)", "(/x/tests/test_Ëß£Ê≥ï.cpp:5)"] {
            assert_eq!((line("test_解法.cpp", text), line("解法.cpp", text)), (Some("5".into()), None), "{text}");
        }
        assert_eq!(line("解法.cpp", "/x/Ëß£Ê≥ï.cpp:7:3: runtime error"), Some("7".into()));
        assert_eq!(line("a 漢 b.py", "  File \"/x/a 漢 b.py\", line 12, in f"), Some("12".into()));
    }

    #[test]
    fn shows_the_code_of_a_test() {
        let cpp = "namespace a { void test_x() { assert(0); } }\n// void test_y() {\n  static void test_y()\n  {\n      f({1});\n\n      if (x) {\n          g();\n      }\n  }\nvoid\ntest_z() { int x = 1;\n    g(); }\nnamespace b {\nvoid test_x() {\n    h();\n}\n}\nvoid test_e() {\n}\nvoid test_open() {\n  x";
        let found = c_tests(cpp);
        let code: Vec<_> = found.names.iter().map(String::as_str).zip(found.bodies.iter().map(|body| code_of(cpp, *body, None))).collect();
        let wanted = [
            ("a::test_x", "namespace a { void test_x() { assert(0); } }"),
            ("test_y", "f({1});\n\nif (x) {\n    g();\n}"),
            ("test_z", "test_z() { int x = 1;\n    g(); }"),
            ("b::test_x", "h();"),
            ("test_e", "void test_e() {"),
            ("test_open", ""),
        ];
        assert_eq!(code, wanted.map(|(name, code)| (name, code.to_string())));
        assert_eq!(code_of(cpp, found.bodies[1], Some(5)), "f({1});");
        let text = "a(1); // one; {\nassert(\n  f(\"};\", 1'000) /* ;\n ; */ == g({1, 2})\n); // two\nfor (int i = 0; i < 3; i++) {\n  h(';');\n}\n";
        assert_eq!([1, 2, 6, 7].map(|line| statement_end(text, line)), [1, 5, 6, 7]);
        assert_eq!(statement_end("int a = 1 / b // C:\\\n  // on\n  + 2;\n", 1), 3);
        assert_eq!(statement_end("int a = 1 / b // C:\\ \r\n  // on\r\n  + f(\"x\\\n y\");\r\n", 1), 4);
        assert_eq!(statement_end("vector<int> v = {\n  1,\n  2};\nf(v);\n", 1), 3);
        let off = "#if 0\nvoid test_old() { it's }\n#if X\n#endif\nvoid test_old2() {}\n#else\nvoid test_new() {}\n#endif\n#if 1\nvoid test_on() {}\n#endif\n#  if 0 // later\nvoid test_off() {}\n#endif\nvoid test_after() {}\n";
        assert_eq!(c_tests(off).names, ["test_new", "test_on", "test_after"]);
        let parts = "#if 0\nvoid test_a() {}\n#elif 0\nvoid test_b() {}\n#elif X\nvoid test_c() {}\n#else\nvoid test_d() {}\n#endif\n#if (1)\nvoid test_e() {}\n#elif X\nvoid test_f() {}\n#else\nvoid test_g() {}\n#endif\n#ifdef X\n#if 0\n#else\nvoid test_h() {}\n#endif\n#else\nvoid test_i() {}\n#endif\n#else\n#endif\n#if 10\nvoid test_j() {}\n#endif\n";
        let comments = "#if 0 /* x */ || 1\nvoid test_a() {}\n#endif\n#if /* 1 */ 0 // 1\nvoid test_b() {}\n#endif /* over\nvoid test_c() {}\ntwo lines */\n#define ALL \"/*\"\nvoid test_d() {}\n#if \\\n 0\nvoid test_e() {}\n#endif\n";
        assert_eq!(c_tests(comments).names, ["test_a", "test_d"]);
        let skipped = "#if 0\n/*\n#if 0\n*/\n// #if 0 /*\ndon't /* \n\"/*\" '\\'' '\"' /* \" */\n#endif\nvoid test_a() {}\n/*\n*/ #if 0\nvoid test_b() {}\n/* */ #else\nvoid test_c() {}\n#endif\n// a \\\r\n#if 0\nvoid test_d() {}\n#define A \"/*\" // b /* c\nvoid test_e() {}\n#if 0\nauto a = R\"(\n/*\n#endif\n)\";\n#endif\nvoid test_f() {}\n// \\ \t\n#if 0\n#if 1 \\  \n - 1 \\ \r\n\nvoid test_g() {}\n#endif\n#if \\ \n0\nvoid test_h() {}\n#endif\n#if 0\nint a = 0xf'f00; /* b\n#if 0\n*/\n#endif\nvoid test_i() {}\n#define A R\"({\"a\":\"b/*\"})\"\n#define B '\"' // /*\n#define C 1'0 /* '\n*/\nvoid test_j() {}\nconst char* s = \"a\\\\\nn /* \\\\ \r\n\" /* \"; // \";\nvoid test_k() {}\n";
        assert_eq!(c_tests(skipped).names, ["test_a", "test_c", "test_d", "test_e", "test_f", "test_g", "test_i", "test_j", "test_k"]);
        assert_eq!(c_tests(parts).names, ["test_c", "test_d", "test_e", "test_h", "test_i", "test_j"]);
        let long: String = (1..=50).map(|i| format!("    x({i})\n")).collect();
        let shown = |at| code_of(&long, (1, 50), at);
        assert!(shown(Some(40)).starts_with("…\nx(27)\n") && shown(Some(40)).ends_with("x(40)"), "{}", shown(Some(40)));
        assert!(shown(None).starts_with("x(1)\n") && shown(None).ends_with("x(14)\n…"), "{}", shown(None));
        assert_eq!((shown(Some(1)), code_of("", (1, 3), None)), ("x(1)".into(), String::new()));
    }
}
