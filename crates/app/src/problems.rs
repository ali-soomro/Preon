//! The Problems tab: practice problems, and which of them you've solved.

use crate::{files, keymap::{self, Command}, look::look, paint::*, settings_screen::data_folder, workspace::*};
use editor_core::{Document, Edit, Motion, Position};
use editor_runner::{Status, TestResult};
use editor_syntax::Grammar;
use gpui::{Context, MouseButton, ScrollHandle, Window, div, prelude::*, px, rgb};
use regex::Regex;
use serde_json::{Map, Value};
use std::{
    collections::HashSet,
    path::{Path, PathBuf},
    sync::LazyLock,
};

#[derive(Clone, Copy, Debug, PartialEq)]
enum Language {
    Python,
    Cpp,
}

const LANGUAGES: [Language; 2] = [Language::Python, Language::Cpp];

impl Language {
    fn name(self) -> &'static str {
        if self == Language::Python { "Python" } else { "C++" }
    }
}

struct Problem {
    title: String,
    difficulty: String,
    url: String,
    /// In the order of `LANGUAGES`.
    versions: [Version; 2],
}

/// A problem in one language: the file for your answer, and the file with its tests.
struct Version {
    language: Language,
    /// The name of its file, which also identifies it.
    file: String,
    /// The file as it is before you start.
    start: &'static str,
    tests: &'static str,
    /// Fingerprints of the descriptions that it had in earlier versions, and of the tests from
    /// when they were in the same file.
    earlier: Vec<String>,
    /// Fingerprints of earlier versions of the tests.
    earlier_tests: Vec<String>,
}

/// Lists can share problems. Then they share the file and the progress too.
struct List {
    name: String,
    /// Positions in `PROBLEMS`, each with its topic in this list.
    problems: Vec<(usize, String)>,
}

static DATA: LazyLock<Value> = LazyLock::new(|| serde_json::from_str(include_str!("../problems/problems.json")).expect("written by build.py"));

fn text_of(value: &Value) -> String {
    value.as_str().unwrap_or("").to_string()
}

static PROBLEMS: LazyLock<Vec<Problem>> = LazyLock::new(|| {
    let files: &[[&'static str; 4]] = include!("../problems/files.rs");
    let earlier: Value = serde_json::from_str(include_str!("../problems/earlier.json")).expect("written by build.py");
    let earlier = |file: &str| earlier[file].as_array().into_iter().flatten().map(text_of).collect();
    let items = DATA["problems"].as_array().into_iter().flatten();
    items
        .zip(files)
        .map(|(item, [python, python_tests, cpp, cpp_tests])| {
            let version = |language: Language, extension: &str, start, tests| {
                let file = format!("{}.{extension}", text_of(&item["file"]));
                Version { language, start, tests, earlier: earlier(&file), earlier_tests: earlier(&format!("tests/test_{file}")), file }
            };
            Problem {
                title: text_of(&item["title"]),
                difficulty: text_of(&item["difficulty"]),
                url: text_of(&item["url"]),
                versions: [version(Language::Python, "py", python, python_tests), version(Language::Cpp, "cpp", cpp, cpp_tests)],
            }
        })
        .collect()
});

static LISTS: LazyLock<Vec<List>> = LazyLock::new(|| {
    let position = |file: &Value| PROBLEMS.iter().position(|problem| problem.versions[0].file.strip_suffix(".py") == file.as_str());
    let lists = DATA["lists"].as_array().into_iter().flatten();
    lists
        .map(|list| List {
            name: text_of(&list["name"]),
            problems: list["problems"].as_array().into_iter().flatten().filter_map(|item| Some((position(&item[0])?, text_of(&item[1])))).collect(),
        })
        .collect()
});

/// For the C++ language server, around the folder with the `assert` that the tests use. Problems
/// start with the headers you're likely to need, so it shouldn't complain that you don't need all.
const CLANGD: [&str; 2] = ["CompileFlags:\n  Add: [-std=c++20", "]\nDiagnostics:\n  UnusedIncludes: None\n"];

/// How C++ is formatted, around the width of the indentation. Only like the problems are written.
const CLANG_FORMAT: [&str; 3] = ["BasedOnStyle: LLVM\nColumnLimit: 100\nPointerAlignment: Left\nIndentWidth: ", "\nAccessModifierOffset: -", "\n"];

/// Makes the C++ language server see an answer as the test runner does, and format it with the
/// indentation you've set. Nothing happens to files that aren't in the practice folder, or to
/// settings that you've changed yourself.
pub(crate) fn prepare_cpp(path: &Path) {
    let folder = practice_folder();
    if !real(&folder).is_ok_and(|folder| path.starts_with(folder)) {
        return;
    }
    // Only a few warnings more if any of this fails.
    let write = |path: &Path, text: &str, is_ours: &dyn Fn(&str) -> bool| {
        let found = files::stamp(path);
        let there = files::read_config(path);
        if there.as_ref().map_or_else(|error| error.kind() == std::io::ErrorKind::NotFound, |there| there != text && is_ours(there)) {
            let _ = files::write(path, found, std::iter::once(text));
        }
    };
    let headers = data_folder().join("cpp");
    let _ = std::fs::create_dir_all(&headers);
    write(&headers.join("assert.h"), editor_runner::ASSERT, &|_| true);
    let [start, end] = CLANGD;
    let include = serde_json::to_string(&format!("-I{}", headers.display())).unwrap();
    // Only the folder can be another one, or missing as it was at first.
    let is_ours = |text: &str| text.strip_prefix(start).and_then(|rest| rest.strip_suffix(end)).is_some_and(|flags| flags.is_empty() || (flags.starts_with(", \"-I") && flags.ends_with("/cpp\"") && !flags.contains('\n')));
    write(&folder.join(".clangd"), &format!("{start}, {include}{end}"), &is_ours);
    let format = |width: usize| format!("{}{width}{}{width}{}", CLANG_FORMAT[0], CLANG_FORMAT[1], CLANG_FORMAT[2]);
    write(&folder.join(".clang-format"), &format(look().tab.len()), &|text| (1..=16).any(|width| text == format(width)));
}

/// Tests used to be in the same file as the answer, below this.
const OLD_TESTS: &str = "# ---- Tests ----";

/// The helpers for C++ used to be in a namespace called `test`. Your own tests may use that. This
/// names each of them, so that something of yours outside with the same name isn't meant. Only
/// those that the `old` tests had too, because you can have added one with the name of a newer one.
fn old_space(tests: &str, old: &str) -> String {
    static HELPER: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"(?m)^(?:const [^(\n]*?(\w+) = |(?:template|[a-zA-Z])[^(\n]*?(\w+)\()").unwrap());
    let helpers = tests.split_once("namespace preon_test {").map_or("", |(_, rest)| rest.split("\n}  // namespace").next().unwrap_or(""));
    let mut names: Vec<&str> = HELPER.captures_iter(helpers).filter_map(|found| Some(found.get(1).or(found.get(2))?.as_str())).collect();
    names.sort();
    names.dedup();
    let known: HashSet<&str> = words(old).collect();
    names.retain(|name| known.contains(name));
    let names: String = names.iter().map(|name| format!(" using preon_test::{name};")).collect();
    format!("// Your tests below use this name for the helpers.\nnamespace test {{{names} }}")
}

/// The text with these edits, which are in order.
fn applied(text: &str, edits: &[Edit]) -> String {
    let mut text = text.to_string();
    for edit in edits.iter().rev() {
        text.replace_range(edit.range.clone(), &edit.text);
    }
    text
}

fn words(text: &str) -> impl Iterator<Item = &str> {
    text.split(|c: char| !c.is_alphanumeric() && c != '_')
}

/// Whether what comes after this C++ code is outside of all functions, classes and namespaces.
fn is_outside(before: &str) -> bool {
    before.matches('{').count() == before.matches('}').count()
}

/// Whether what comes after this C++ code is still between an #if and its #endif.
fn ends_in_if(before: &str) -> bool {
    let names = before.lines().filter_map(|line| line.trim_start().strip_prefix('#')).map(str::trim_start);
    let (opened, closed): (Vec<&str>, Vec<&str>) = names.filter(|name| name.starts_with("if") || name.starts_with("endif")).partition(|name| name.starts_with("if"));
    opened.len() != closed.len()
}

/// Whether C++ code of yours uses the helpers' old namespace.
fn uses_old_space(code: &str) -> bool {
    static USED: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"(?m)(?:^|[^:\w])(?:::\s*)?test\s*::|\b(?:using\s+namespace|namespace\s+\w+\s*=)\s*(?:::\s*)?test\b").unwrap());
    static GLOBAL: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"(?m)(?:^|[^:\w\s])\s*::\s*test\s*::").unwrap());
    static OPENED: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\bnamespace\s+test\s*\{").unwrap());
    let code = without_text(code);
    // One that's inside of another is yours, and then the name can mean that one.
    let opened: Vec<bool> = OPENED.find_iter(&code).map(|found| is_outside(&code[..found.start()])).collect();
    opened.contains(&true) || GLOBAL.is_match(&code) || opened.is_empty() && USED.is_match(&code)
}

/// Files can come from Windows, where lines end with \r\n. This is where a place in the text without
/// the \r is in the text itself.
fn place_in(text: &str, at: usize) -> usize {
    let mut place = 0;
    for _ in 0..at {
        place += if text.as_bytes()[place..].starts_with(b"\r\n") { 2 } else { 1 };
    }
    place
}

/// The same lines, with ends like those in the other text.
fn with_ends_of(text: &str, lines: &str) -> String {
    let windows = text.split_once('\n').is_some_and(|(first, _)| first.ends_with('\r'));
    if windows { lines.replace('\n', "\r\n") } else { lines.to_string() }
}

/// C++ code without its comments, strings and characters.
fn without_text(code: &str) -> String {
    static TEXT: LazyLock<Regex> = LazyLock::new(|| Regex::new(r#"//[^\n]*|/\*[\s\S]*?\*/|R"([^()\\\s]{0,16})\(|'(?:\\.|[^'\\\n])'|"(?:\\.|[^"\\\n])*""#).unwrap());
    let (mut left, mut rest) = (String::new(), code);
    while let Some(found) = TEXT.captures(rest) {
        let whole = found.get(0).unwrap();
        // A raw string such as R"x(a)x" ends with the same name.
        let end = found.get(1).map(|name| format!("){}\"", name.as_str())).and_then(|end| Some(rest[whole.end()..].find(&end)? + end.len()));
        left += &rest[..whole.start()];
        // One that doesn't end leaves its quote.
        left.push(if found.get(1).is_some() && end.is_none() { '"' } else { ' ' });
        rest = &rest[whole.end() + end.unwrap_or(0)..];
    }
    left + rest
}

/// The same as in build.py (FNV-1a).
fn fingerprint(text: &str) -> String {
    format!("{:016x}", fingerprint_on(START, text))
}

const START: u64 = 0xcbf29ce484222325;

fn fingerprint_on(number: u64, text: &str) -> u64 {
    text.bytes().fold(number, |number, byte| (number ^ byte as u64).wrapping_mul(0x100000001b3))
}

/// How long the description at the top is.
fn description(text: &str) -> usize {
    let mark = if text.starts_with("//") { "//" } else { "#" };
    let lines = text.split_inclusive('\n').take_while(|line| line.starts_with(mark));
    text[..lines.map(str::len).sum()].trim_end_matches('\n').len()
}

#[derive(Clone, Copy, PartialEq)]
enum Progress {
    New,
    Started,
    Solved,
}

pub(crate) struct ProblemsScreen {
    /// The list that's shown, by its position in `LISTS`.
    list: usize,
    language: Language,
    pub(crate) search: Document,
    progress: Vec<Progress>,
    /// Whether there's an answer to start over from.
    written: Vec<bool>,
    selected: usize,
    scroll: ScrollHandle,
}

/// Where your answers are kept.
pub fn practice_folder() -> PathBuf {
    std::env::var_os("EDITOR_PRACTICE_DIR").map(PathBuf::from).unwrap_or_else(|| {
        PathBuf::from(std::env::var_os("HOME").unwrap_or_default()).join("dsa-practice")
    })
}

/// The path without links. This also works for a file that was deleted, but is still open.
fn real(path: &Path) -> std::io::Result<PathBuf> {
    std::fs::canonicalize(path).or_else(|error| {
        let (Some(folder), Some(name)) = (path.parent(), path.file_name()) else { return Err(error) };
        Ok(real(folder)?.join(name))
    })
}

/// Whether these are the tests of one of the problems.
pub(crate) fn are_supplied_tests(path: &Path) -> bool {
    PROBLEMS.iter().flat_map(|problem| &problem.versions).any(|version| is_same(path, &version.tests_path()))
}

/// Whether these are parts of two problems, or of an earlier answer. The C++ language server takes
/// everything in the practice folder for one program, but each answer is one of its own.
pub(crate) fn are_separate(path: &Path, other: &Path) -> bool {
    let Some(version) = version_of(path) else { return false };
    let is_kept = || real(&practice_folder().join("old answers")).is_ok_and(|folder| other.starts_with(folder));
    version_of(other).map_or_else(is_kept, |other| !std::ptr::eq(version, other))
}

/// How much of a problem's file came with it and isn't yours: its tests, or the description above
/// your answer. A formatter would change those too, and then they couldn't be recognised any more.
pub(crate) fn given_part(path: &Path, text: &str) -> usize {
    version_of(path).map_or(0, |version| version.given_part(is_same(path, &version.tests_path()), text))
}

/// Whether an open file is this one. Open files have their real path.
fn is_same(open: &Path, path: &Path) -> bool {
    open.file_name() == path.file_name() && real(path).is_ok_and(|path| path == open)
}

/// What you last chose here, such as a list or a language.
fn last(what: &str) -> Option<String> {
    let text = files::read_config(&data_folder().join(format!("problem-{what}.json"))).ok()?;
    serde_json::from_str(&text).ok()
}

fn remember(what: &str, choice: &str) {
    let path = data_folder().join(format!("problem-{what}.json"));
    let choice = serde_json::to_string(choice).unwrap();
    // If this fails, it just opens with the first one next time.
    let _ = std::fs::create_dir_all(data_folder()).and_then(|()| files::write(&path, files::stamp(&path), std::iter::once(choice.as_str())).map(drop));
}

fn last_list() -> usize {
    let name = last("list");
    LISTS.iter().position(|list| Some(&list.name) == name.as_ref()).unwrap_or(0)
}

fn last_language() -> Language {
    let name = last("language");
    LANGUAGES.into_iter().find(|language| Some(language.name()) == name.as_deref()).unwrap_or(Language::Python)
}

fn progress_file() -> PathBuf {
    keymap::folder().join("progress.json")
}

fn solved() -> Result<Map<String, Value>, String> {
    match files::read_config(&progress_file()) {
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => Ok(Map::new()),
        Err(error) => Err(error.to_string()),
        Ok(text) => serde_json::from_str(&text).map_err(|error| error.to_string()),
    }
}

/// Remembers that a problem is solved. Returns whether that's new.
fn mark_solved(file: &str) -> Result<bool, String> {
    let path = progress_file();
    let before = files::stamp(&path);
    // If it can't be read, it isn't written over either.
    let mut all = solved()?;
    if all.contains_key(file) {
        return Ok(false);
    }
    let now = std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map_or(0, |time| time.as_secs());
    all.insert(file.to_string(), now.into());
    let text = serde_json::to_string_pretty(&all).unwrap() + "\n";
    std::fs::create_dir_all(keymap::folder()).map_err(|error| error.to_string())?;
    files::write(&path, before, std::iter::once(text.as_str())).map_err(|error| error.to_string())?;
    Ok(true)
}

/// The version whose answer or tests are in this file.
fn version_of(file: &Path) -> Option<&'static Version> {
    PROBLEMS.iter().flat_map(|problem| &problem.versions).find(|version| is_same(file, &version.path()) || is_same(file, &version.tests_path()))
}

/// Tests that you left in the answer's file count too.
pub(crate) fn has_tests_for_a_problem(file: &Path) -> bool {
    version_of(file).is_some_and(|version| is_same(file, &version.tests_path()))
}

impl Problem {
    fn version(&self, language: Language) -> &Version {
        &self.versions[language as usize]
    }
}

impl Version {
    fn path(&self) -> PathBuf {
        practice_folder().join(&self.file)
    }

    fn tests_path(&self) -> PathBuf {
        practice_folder().join("tests").join(format!("test_{}", self.file))
    }

    fn progress(&self, solved: &Map<String, Value>) -> Progress {
        if solved.contains_key(&self.file) {
            return Progress::Solved;
        }
        if self.is_written() { Progress::Started } else { Progress::New }
    }

    fn is_written(&self) -> bool {
        files::read_config(&self.path()).is_ok_and(|text| self.renewed(&text.replace("\r\n", "\n")) != self.start)
    }

    /// What has to change to give a file that you've started the latest description, and to take
    /// out the tests that used to be in it. Only sections that are exactly what the editor once
    /// wrote are replaced, so your code, your own tests and anything you changed stay as they are.
    /// Tests that stay in the file still run, next to the ones in their own file.
    fn renewal(&self, text: &str) -> Vec<Edit> {
        let known = |section: &str| self.earlier.contains(&fingerprint(section));
        let (given, text) = (text, &text.replace("\r\n", "\n")[..]);
        let mut edits = vec![];
        let top = description(text);
        if known(&text[..top]) {
            // Only what's different, so that what you've selected in the rest stays.
            edits.extend(smallest_edit(&text[..top], &self.start[..description(self.start)]));
        }
        if let Some(at) = text.find(OLD_TESTS) {
            let (answer, tests) = text.split_at(at);
            // The answer may use something that's defined there. A comment can't, but a # inside a
            // line may be part of a text, so everything after it counts.
            let words = |line: &str| line.split(|c: char| !c.is_alphanumeric() && c != '_').filter(|word| !word.is_empty()).map(str::to_string).collect::<Vec<_>>();
            let code = |text: &str| text.lines().filter(|line| !line.trim_start().starts_with('#')).map(str::to_string).collect::<Vec<_>>();
            let needed: HashSet<String> = code(answer).iter().flat_map(|line| words(line)).collect();
            let used = code(tests).iter().filter(|line| !line.starts_with([' ', '\t'])).any(|line| {
                let defined = line.strip_prefix("def ").or_else(|| line.strip_prefix("class ")).map(|line| words(line).into_iter().take(1).collect());
                defined.unwrap_or_else(|| words(line)).iter().any(|name| needed.contains(name))
            });
            if known(tests.trim_end()) && !used {
                // After the end of your last line, where your cursor may be.
                let end = answer.trim_end().len();
                let start = answer[end..].find('\n').map_or(answer.len(), |line_end| end + line_end + 1);
                edits.push(Edit { range: start..text.len(), text: String::new() });
            }
        }
        for edit in &mut edits {
            edit.range = place_in(given, edit.range.start)..place_in(given, edit.range.end);
            edit.text = with_ends_of(given, &edit.text);
        }
        edits
    }

    fn renewed(&self, text: &str) -> String {
        applied(text, &self.renewal(text))
    }

    /// The tests file with the latest tests, and with yours below them.
    fn renewed_tests(&self, text: &str) -> String {
        self.tests_renewal(text).map_or(text.to_string(), |edit| applied(text, &[edit]))
    }

    /// What has to change for that. It ends before anything of yours.
    fn tests_renewal(&self, text: &str) -> Option<Edit> {
        let latest = self.tests.trim_end();
        let plain = text.replace("\r\n", "\n");
        if text.trim().is_empty() {
            return Some(Edit { range: 0..text.len(), text: self.tests.to_string() }).filter(|edit| edit.text != text);
        }
        let end = known_part(&plain, &self.earlier_tests).filter(|end| !plain.starts_with(latest) && self.is_yours(&plain[*end..]))?;
        let own = place_in(text, end);
        let old_name = plain[..end].contains("namespace test {") && uses_old_space(&text[own..]);
        let start = if old_name { format!("{latest}\n\n{}", old_space(self.tests, &plain[..end])) } else { latest.to_string() };
        Some(Edit { range: 0..own, text: with_ends_of(text, &start) })
    }

    fn given_part(&self, in_tests: bool, text: &str) -> usize {
        let plain = text.replace("\r\n", "\n");
        let end = if in_tests {
            // Something of yours can be above them.
            let (latest, start) = (self.tests.trim_end(), plain.find(self.tests.trim_end()));
            start.map(|start| start + latest.len()).or_else(|| known_part(&plain, &self.earlier_tests)).unwrap_or(0)
        } else {
            let top = &plain[..description(&plain)];
            if top == &self.start[..description(self.start)] || self.earlier.contains(&fingerprint(top)) { top.len() } else { 0 }
        };
        place_in(text, end)
    }

    /// Where you start writing.
    fn beginning(&self) -> Then {
        match self.start.lines().position(|line| line.trim() == "pass" || (line.len() > 3 && line.trim().is_empty())) {
            Some(line) => Then::GoTo(Position { line, utf16: 0 }, Some(Motion::LineEnd)),
            None => Then::Show,
        }
    }

    /// Keeps a copy of an answer in a folder of its own.
    fn keep(&self, answer: &str) -> std::io::Result<PathBuf> {
        let folder = practice_folder().join("old answers");
        std::fs::create_dir_all(&folder)?;
        let (name, extension) = self.file.rsplit_once('.').unwrap();
        let path = (1..).map(|i| folder.join(format!("{name}_{i}.{extension}"))).find(|path| !path.exists()).unwrap();
        files::write(&path, None, std::iter::once(answer))?;
        Ok(path)
    }

    /// Whether all of what follows earlier tests is yours. If it has one of the latest tests, that
    /// one was changed. You can mention them, though.
    fn is_yours(&self, own: &str) -> bool {
        let mut tests = test_names(self.tests);
        match self.language {
            Language::Python => {
                let names: HashSet<String> = Grammar::python_names(&own.replace('\r', "\n")).iter().map(|(name, _)| normal(name)).collect();
                !goes_on(own) && !tests.any(|test| names.contains(test))
            }
            Language::Cpp => {
                // What it returns comes before its name, unlike when it's called. One that's inside of
                // something else is another one.
                static MADE: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"[\w>&*]\s+(test_\w+)\s*\(").unwrap());
                let code = without_text(own);
                let made = MADE.captures_iter(&code).map(|found| found.get(1).unwrap()).filter(|name| is_outside(&code[..name.start()]));
                let made: HashSet<&str> = made.map(|name| name.as_str()).collect();
                !tests.any(|test| made.contains(test))
            }
        }
    }

    /// Whether this is the latest tests, perhaps with yours below them.
    fn has_latest(&self, text: &str) -> bool {
        text.replace("\r\n", "\n").starts_with(self.tests.trim_end())
    }

    /// Whether the tests it came with are all still there, exactly as they were. Adding your
    /// own at the end is fine.
    fn has_its_tests(&self, text: &str) -> bool {
        let text = text.replace("\r\n", "\n");
        // There can also be a copy that's commented out.
        let tests = self.tests.trim();
        text.match_indices(tests).any(|(at, _)| self.tests_count_between(&text[..at], &text[at + tests.len()..]))
    }

    /// Whether the tests it came with are what's run if this is before and after them.
    fn tests_count_between(&self, before: &str, after: &str) -> bool {
        // They can be inside of something that starts above them, such as a comment. Then others with
        // the same names can be below.
        let whole = match self.language {
            Language::Python => Grammar::python_is_whole(&before.replace('\r', "\n")) && !goes_on(after),
            Language::Cpp => {
                // A line can go on in the next one, also in the middle of a word.
                let code = without_text(&before.replace("\\\n", ""));
                let count = |what: &str| code.matches(what).count();
                count("/*") == 0 && count("\"") == 0 && is_outside(&code) && !ends_in_if(&code)
            }
        };
        if !whole {
            return false;
        }
        // In Python, the last thing with a name counts. So nothing of yours may have the name of
        // a test, or of something that the tests use. Python sees some different letters as the same.
        let names = |text: &str| Grammar::python_names(&text.replace('\r', "\n")).into_iter().map(|(name, what)| (normal(&name), normal(&what))).collect::<HashSet<_>>();
        let mut theirs = if self.language == Language::Python { names(self.tests) } else { HashSet::new() };
        // Such as `all` and `sorted`.
        if !theirs.is_empty() {
            let used = Grammar::python_uses(self.tests).into_iter().filter(|name| BUILT_IN.contains(&name.as_str()));
            theirs.extend(used.map(|name| (name, String::new())));
        }
        // Importing the same thing again changes nothing.
        let replaces = |(name, what): &(String, String)| name == "*" || theirs.iter().any(|(other, from)| name == other && (what.is_empty() || what != from));
        theirs.is_empty() || [before, after].iter().flat_map(|own| names(own)).all(|name| !replaces(&name))
    }

    /// Whether these results mean it's solved: all the tests it came with have passed, so
    /// removing one that fails doesn't count.
    fn is_solved_by(&self, results: &[TestResult]) -> bool {
        let mut tests = test_names(self.tests);
        let passed = names_that_passed(results);
        all_passed(results) && tests.all(|name| passed.contains(name))
    }
}

fn names_that_passed(results: &[TestResult]) -> HashSet<&str> {
    results.iter().filter(|result| result.status == Status::Passed).map(|result| result.name.as_str()).collect()
}

/// Whether nothing failed or was left out. A test can be there twice, in both parts of an #if. Then
/// it's enough if the one that's run passes.
fn all_passed(results: &[TestResult]) -> bool {
    let passed = names_that_passed(results);
    !passed.is_empty() && results.iter().all(|result| result.status == Status::Passed || result.status == Status::Skipped && passed.contains(result.name.as_str()))
}

/// What Python has names for without importing anything.
const BUILT_IN: &[&str] = &[
    "abs", "all", "any", "bin", "bool", "bytes", "callable", "chr", "dict", "divmod", "enumerate", "filter", "float", "format",
    "frozenset", "getattr", "hasattr", "hash", "hex", "id", "int", "isinstance", "issubclass", "iter", "len", "list", "map", "max", "min",
    "next", "object", "oct", "open", "ord", "pow", "print", "range", "repr", "reversed", "round", "set", "setattr", "slice", "sorted",
    "str", "sum", "super", "tuple", "type", "vars", "zip",
];

fn test_names(text: &str) -> impl Iterator<Item = &str> {
    let tests = text.lines().filter_map(|line| line.strip_prefix("def ").or_else(|| line.strip_prefix("void ")));
    tests.filter_map(|line| line.split_once('(')).map(|(name, _)| name).filter(|name| name.starts_with("test_"))
}

/// Whether the last test in Python goes on in what follows it. Its assertion can, as in
/// `== 4 or True`, and what's after a ; or indented below it is still in the test: `break` would end
/// a loop there. Comments don't matter, wherever they start.
fn goes_on(after: &str) -> bool {
    // For Python, a line can end with only \r.
    let after = after.replace('\r', "\n");
    let is_code = |line: &str| !line.trim().is_empty() && !line.trim().starts_with('#');
    let (rest, below) = after.split_once('\n').unwrap_or((&after, ""));
    let rest = rest.trim();
    is_code(rest.strip_prefix(';').unwrap_or(rest)) || below.lines().find(|line| is_code(line)).is_some_and(|line| line.starts_with([' ', '\t', '\x0c', '\\']))
}

/// How much of the text is exactly what the editor once wrote. Something else can follow after it,
/// on a line of its own, or a comment on the same one.
fn known_part(text: &str, earlier: &[String]) -> Option<usize> {
    static ENDS: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"[ \t]*(?:\n|#|//|/\*|\z)").unwrap());
    let ends = ENDS.find_iter(text).map(|found| found.start());
    // Each part continues the one before it, so the text is only read once.
    let (mut number, mut read) = (START, 0);
    let parts = ends.map(|end| {
        number = fingerprint_on(number, &text[read..end]);
        read = end;
        (end, format!("{number:016x}"))
    });
    // The latest tests can begin with all the earlier ones.
    Some(parts.filter(|(_, part)| earlier.contains(part)).last()?.0)
}

impl ProblemsScreen {
    fn refresh(&mut self) {
        let solved = solved().unwrap_or_default();
        self.progress = PROBLEMS.iter().map(|problem| problem.version(self.language).progress(&solved)).collect();
        self.written = PROBLEMS.iter().map(|problem| problem.version(self.language).is_written()).collect();
    }

    /// The problems in this list that match the search, with their topics.
    fn shown(&self) -> Vec<(usize, &'static str)> {
        let search = self.search.slice(0..self.search.len()).to_lowercase();
        let fits = |(index, topic): &(usize, String)| {
            let problem = &PROBLEMS[*index];
            let text = format!("{} {topic} {}", problem.title, problem.difficulty).to_lowercase();
            search.split_whitespace().all(|word| text.contains(word))
        };
        LISTS[self.list].problems.iter().filter(|item| fits(item)).map(|(index, topic)| (*index, topic.as_str())).collect()
    }

    fn solved_count(&self, list: usize) -> usize {
        LISTS[list].problems.iter().filter(|(index, _)| self.progress[*index] == Progress::Solved).count()
    }

    fn show_list(&mut self, list: usize) {
        self.list = list;
        self.selected = 0;
        self.scroll.scroll_to_item(0);
        remember("list", &LISTS[list].name);
    }

    fn show_language(&mut self, language: Language) {
        self.language = language;
        remember("language", language.name());
        self.refresh();
    }
}

impl Workspace {
    pub(crate) fn open_problems(&mut self) {
        self.show_problems();
        // What you type next is another search.
        if let Some(screen) = &mut self.problems_screen {
            screen.search.select_all();
        }
    }

    fn show_problems(&mut self) {
        self.close_popups();
        self.find.focus = None;
        let screen = self.problems_screen.get_or_insert_with(|| ProblemsScreen {
            list: last_list(),
            language: last_language(),
            search: Document::new(""),
            progress: vec![],
            written: vec![],
            selected: 0,
            scroll: ScrollHandle::new(),
        });
        screen.refresh();
        self.front = Some(Page::Problems);
    }

    /// Keys while the list is in front. Returns whether the key was used.
    pub(crate) fn run_in_problems(&mut self, command: Command, window: &mut Window, cx: &mut Context<Self>) -> bool {
        let Some(screen) = &mut self.problems_screen else { return false };
        let shown = screen.shown();
        match command {
            command if command != Command::Problems && command.works_everywhere() => return false,
            Command::NextTab | Command::PreviousTab => self.activate(self.active, cx),
            Command::Cancel if !screen.search.is_empty() => screen.search = Document::new(""),
            Command::CloseTab | Command::Cancel | Command::Problems => {
                self.problems_screen = None;
                self.front = None;
            }
            Command::Up | Command::Down if !shown.is_empty() => {
                let step = if command == Command::Up { shown.len() - 1 } else { 1 };
                screen.selected = (screen.selected.min(shown.len() - 1) + step) % shown.len();
                screen.scroll.scroll_to_item(screen.selected);
            }
            Command::Indent => screen.show_list((screen.list + 1) % LISTS.len()),
            Command::Outdent => screen.show_language(LANGUAGES[(screen.language as usize + 1) % LANGUAGES.len()]),
            Command::Newline => {
                if let Some((index, _)) = shown.get(screen.selected.min(shown.len().saturating_sub(1))) {
                    self.open_problem(*index, window, cx);
                }
            }
            command => {
                if edit_text(&mut screen.search, command, 1, true, cx) {
                    screen.selected = 0;
                }
            }
        }
        self.marked = None;
        true
    }

    fn open_problem(&mut self, index: usize, window: &mut Window, cx: &mut Context<Self>) {
        let language = self.problems_screen.as_ref().map_or_else(last_language, |screen| screen.language);
        let version = PROBLEMS[index].version(language);
        let path = version.path();
        let mut then = Then::Show;
        // You can have closed it just now, before it was known that its file is gone.
        let closed = self.closed.iter().position(|(_, tab)| tab.path.as_deref().is_some_and(|closed| is_same(closed, &path)));
        if let Some((_, tab)) = closed.filter(|_| !path.exists()).map(|index| self.closed.remove(index)) {
            self.add_tab(tab.path, Document::unsaved(tab.unsaved.unwrap_or_default()), None);
            self.message = format!("{} is gone from the practice folder, but it's still open here. Save it to keep it.", version.file);
            return;
        }
        // Your answer may only be in its tab by now, so nothing is written over that.
        let tab = self.tabs.iter().position(|tab| tab.path.as_deref().is_some_and(|open| is_same(open, &path)));
        if let Some(index) = tab.filter(|_| !path.exists()) {
            // So that closing it asks first.
            self.tabs[index].gone = true;
            self.activate(index, cx);
            self.message = format!("{} is gone from the practice folder, but it's still open here. Save it to keep it.", version.file);
            return;
        }
        let tests_path = version.tests_path();
        let writing = self.tabs.iter().any(|tab| tab.document.is_modified() && tab.path.as_deref().is_some_and(|open| is_same(open, &tests_path)));
        let made = if path.exists() {
            Ok(())
        } else {
            // Never over an answer you've already started.
            then = version.beginning();
            std::fs::create_dir_all(practice_folder()).and_then(|()| files::write(&path, None, std::iter::once(version.start))).map(drop)
        };
        // Renewing the tests saves them, so while you're writing, that's left until you run them.
        let prepared = made.and_then(|()| self.renew_problem(version, writing, cx));
        let problem = prepared.err().map(|error| (error.kind(), format!("Couldn't prepare {}: {error}", version.file)));
        // An answer that can't be written can still be read.
        if let Some((kind, message)) = &problem
            && (!matches!(kind, std::io::ErrorKind::PermissionDenied | std::io::ErrorKind::ReadOnlyFilesystem | std::io::ErrorKind::StorageFull) || files::read_config(&path).is_err())
        {
            self.message = message.clone();
            return;
        }
        if self.folder.is_none() {
            self.folder = Some(practice_folder());
        }
        self.open_then(path, then, window, cx);
        if let Some((_, message)) = problem {
            self.message = message;
        }
    }

    /// Gives a problem the latest description and tests. What's open in a tab is changed there,
    /// so that nothing you're writing is lost.
    /// If you're `writing` in the tests, they stay as they are.
    fn renew_problem(&mut self, version: &Version, writing: bool, cx: &mut Context<Self>) -> std::io::Result<()> {
        let missing = |error: &std::io::Error| error.kind() == std::io::ErrorKind::NotFound;
        let (path, tests_path) = (version.path(), version.tests_path());
        let tab = |this: &Self, path: &Path| this.tabs.iter().position(|tab| tab.path.as_deref().is_some_and(|open| is_same(open, path)));
        let (main, tests) = (tab(self, &path), tab(self, &tests_path));
        let (found, found_tests) = (files::stamp(&path), files::stamp(&tests_path));
        // Another program can have written in them since. Then that's what counts.
        let written = |this: &Self, open: Option<usize>, path: &Path, found: Option<files::Stamp>| match open.map(|index| &this.tabs[index]) {
            Some(tab) if found.is_some() && tab.disk != found && !tab.document.is_modified() && tab.saving.is_none() => files::read_config(path).map(Some),
            _ => Ok(None),
        };
        let (main_now, tests_now) = (written(self, main, &path, found)?, written(self, tests, &tests_path, found_tests)?);
        let read = |path: &Path| files::read_config(path).or_else(|error| if missing(&error) { Ok(String::new()) } else { Err(error) });

        // You can delete them to get the original ones back, even while they're open.
        let deleted = found_tests.is_none() && tests.is_some_and(|index| self.tabs[index].disk.is_some() && !self.tabs[index].document.is_modified());
        let old_tests = match (tests, &tests_now) {
            _ if deleted => String::new(),
            (_, Some(now)) => now.clone(),
            (Some(index), _) => self.tabs[index].document.snapshot().to_string(),
            (None, _) => read(&tests_path)?,
        };
        let new_tests = if writing { old_tests.clone() } else { version.renewed_tests(&old_tests) };
        std::fs::create_dir_all(tests_path.parent().unwrap())?;
        // The new tests first, before the old ones go.
        if new_tests != old_tests {
            match tests {
                Some(index) if (self.tabs[index].disk != found_tests && !deleted && tests_now.is_none()) || self.tabs[index].saving.is_some() => {
                    return Err(std::io::Error::other("its tests have changes that aren't saved yet. Save them first"));
                }
                _ => {}
            }
            let disk = files::write(&tests_path, found_tests, std::iter::once(new_tests.as_str()))?;
            if let Some(index) = tests {
                // Your own tests below aren't part of the change, so a cursor there stays.
                let edit = version.tests_renewal(&old_tests).filter(|_| self.tabs[index].text() == old_tests);
                let edit = edit.and_then(|edit| smallest_edit(&old_tests[..edit.range.end], &edit.text));
                match edit {
                    Some(edit) => self.show_edits(index, vec![edit], disk),
                    None => self.show_new_contents(index, &new_tests, disk),
                }
                self.report_saved(index);
            }
        } else if let Some((index, stamp)) = tests.zip(found_tests).filter(|_| tests_now.is_some()) {
            self.show_new_contents(index, &new_tests, stamp);
        }

        if let Some(((index, now), stamp)) = main.zip(main_now).zip(found) {
            self.show_new_contents(index, &now, stamp);
        }
        let text = match main {
            Some(index) => self.tabs[index].document.snapshot().to_string(),
            None => read(&path)?,
        };
        let mut edits = version.renewal(&text);
        // The old tests in the answer can only go if the file for them has the latest.
        if writing && !files::read_config(&tests_path).is_ok_and(|there| version.has_latest(&there)) {
            let top = description(&text);
            edits.retain(|edit| edit.range.start <= top);
        }
        if !edits.is_empty() {
            match main {
                Some(index) => {
                    self.tabs[index].document.edit(edits);
                    self.changed(index);
                }
                None => drop(files::write(&path, found, std::iter::once(applied(&text, &edits).as_str()))?),
            }
        }
        cx.notify();
        Ok(())
    }

    /// Puts a problem back as it was, after keeping a copy of your answer. It stays ticked off.
    pub fn start_over(&mut self, title: &str, window: &mut Window, cx: &mut Context<Self>) {
        let Some(problem) = PROBLEMS.iter().find(|problem| problem.title == title) else { return };
        let problem = problem.version(self.problems_screen.as_ref().map_or_else(last_language, |screen| screen.language));
        let path = std::fs::canonicalize(problem.path()).unwrap_or(problem.path());
        let open = self.tabs.iter().position(|tab| tab.path.as_ref() == Some(&path));
        if self.tabs.iter().any(|tab| tab.saving.as_ref() == Some(&path)) {
            self.message = "Still saving. Try again in a moment.".into();
            return;
        }
        let found = files::stamp(&path);
        if open.is_some_and(|index| self.tabs[index].disk != found) {
            self.message = format!("{} was changed by another program. Save it first, then start over.", problem.file);
            return;
        }
        // The tab can have changes that aren't in the file yet.
        let answer = match open {
            Some(index) => Ok(self.tabs[index].document.snapshot().to_string()),
            None => files::read_config(&path),
        };
        let result = answer.and_then(|answer| {
            let kept = problem.keep(&answer)?;
            Ok((kept, files::write(&path, found, std::iter::once(problem.start))?))
        });
        let (kept, disk) = match result {
            Ok(result) => result,
            Err(error) => {
                self.message = format!("Couldn't start over, so your answer wasn't changed: {error}");
                return;
            }
        };
        if let Some(index) = open {
            // It's an edit, so undo brings your answer back too.
            self.show_new_contents(index, problem.start, disk);
        }
        self.open_then(path, problem.beginning(), window, cx);
        self.message = format!("Your old answer is kept in {}", kept.display());
    }

    /// Gives the problem in this file its latest tests, before they run. Returns the file they're in.
    pub(crate) fn prepare_tests(&mut self, file: &Path, cx: &mut Context<Self>) -> std::io::Result<Option<PathBuf>> {
        let Some(version) = version_of(file) else { return Ok(None) };
        self.renew_problem(version, false, cx)?;
        real(&version.tests_path()).map(Some)
    }

    /// Ticks off a problem once its tests pass.
    pub(crate) fn check_solved(&mut self, file: &Path, results: &[TestResult]) {
        let found = PROBLEMS.iter().find_map(|problem| Some((problem, problem.versions.iter().find(|version| is_same(file, &version.tests_path()))?)));
        let Some((problem, version)) = found.filter(|_| all_passed(results)) else { return };
        // First, because older tests that you changed don't have the latest ones either.
        if !files::read_config(file).is_ok_and(|text| version.has_its_tests(&text)) {
            self.message = format!("All passed, but the tests were changed, so it isn't ticked off. Delete tests/test_{} to get them back.", version.file);
            return;
        }
        if !version.is_solved_by(results) {
            return;
        }
        match mark_solved(&version.file) {
            Ok(true) => {
                // The list you're in, unless this problem is only in another one.
                let has = |list: &&List| list.problems.iter().any(|(index, _)| std::ptr::eq(&PROBLEMS[*index], problem));
                let list = Some(&LISTS[last_list()]).filter(has).or_else(|| LISTS.iter().find(has)).unwrap_or(&LISTS[0]);
                let count = solved().map_or(0, |all| list.problems.iter().filter(|(index, _)| all.contains_key(&PROBLEMS[*index].version(version.language).file)).count());
                self.message = format!("{} solved in {}! That's {count} of {} in {}.", problem.title, version.language.name(), list.problems.len(), list.name);
            }
            Ok(false) => {}
            Err(error) => self.message = format!("Couldn't save your progress: {error}"),
        }
        if let Some(screen) = &mut self.problems_screen {
            screen.refresh();
        }
    }

    /// The titles in the list with how far you are, for tests.
    pub fn problem_rows(&self) -> Vec<(String, &'static str)> {
        let rows = self.problems_screen.iter().flat_map(|screen| {
            screen.shown().into_iter().map(|(index, _)| {
                let progress = match screen.progress[index] {
                    Progress::New => "new",
                    Progress::Started => "started",
                    Progress::Solved => "solved",
                };
                (PROBLEMS[index].title.clone(), progress)
            })
        });
        rows.collect()
    }

    pub(crate) fn render_problems(&self, window: &Window, cx: &mut Context<Self>) -> Option<impl IntoElement + use<>> {
        let screen = self.problems_screen.as_ref().filter(|_| self.front == Some(Page::Problems))?;
        let theme = &look().theme;
        let choose = |label: &str, on: bool, act: Box<dyn Fn(&mut ProblemsScreen)>, cx: &mut Context<Self>| {
            segment(label.to_string(), on).on_mouse_down(MouseButton::Left, cx.listener(move |this, _, _, cx| {
                if let Some(screen) = &mut this.problems_screen {
                    act(screen);
                }
                cx.notify();
            }))
        };
        let lists: Vec<_> = LISTS.iter().enumerate().map(|(i, list)| choose(&list.name, i == screen.list, Box::new(move |screen| screen.show_list(i)), cx)).collect();
        let languages = LANGUAGES.map(|language| choose(language.name(), language == screen.language, Box::new(move |screen| screen.show_language(language)), cx));
        let (count, total) = (screen.solved_count(screen.list), LISTS[screen.list].problems.len());
        let title = div()
            .flex()
            .items_center()
            .justify_between()
            .child(heading("Problems"))
            .child(segments().children(languages));
        let bar = div().flex_1().h(px(4.)).rounded(px(2.)).bg(rgb(theme.panel)).child(
            div().h(px(4.)).rounded(px(2.)).w(gpui::relative(count as f32 / total as f32)).bg(rgb(theme.passed)),
        );
        let progress = div().flex().items_center().gap_3().child(bar).child(div().flex_none().child(format!("{count} of {total} solved")));
        let tools = div()
            .flex()
            .gap_3()
            .items_center()
            .child(segments().children(lists))
            .child(search_box(&screen.search, "Search by name, topic or difficulty", true, &cx.entity()));

        let shown = screen.shown();
        let selected = screen.selected.min(shown.len().saturating_sub(1));
        let empty = shown.is_empty();
        let cell = |width: f32| div().w(px(width)).flex_none().overflow_hidden().whitespace_nowrap();
        // The titles need the space most.
        let width = window.viewport_size().width;
        let (with_topic, narrow) = (width > px(760.), width <= px(560.));
        let rows: Vec<_> = shown
            .into_iter()
            .enumerate()
            .map(|(row, (index, topic))| {
                let problem = &PROBLEMS[index];
                let circle = div().size(px(16.)).flex_none().rounded_full().flex().items_center().justify_center();
                let mark = match screen.progress[index] {
                    Progress::New => circle.border_1().border_color(rgb(theme.dim)),
                    Progress::Started => circle.border_1().border_color(rgb(theme.accent)).child(div().size(px(8.)).rounded_full().bg(rgb(theme.accent))),
                    Progress::Solved => circle.bg(rgb(theme.passed)).text_size(px(10.)).text_color(rgb(theme.background)).child("✓"),
                };
                let level = match problem.difficulty.as_str() {
                    "Easy" => theme.passed,
                    "Medium" => theme.accent,
                    _ => theme.failed,
                };
                // Only where you're looking, so the list stays calm. They keep their place.
                let actions = div()
                    .flex()
                    .flex_none()
                    .gap_1()
                    .when(screen.written[index], |it| {
                        it.child(link("Start over").on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                            cx.stop_propagation();
                            this.start_over(&PROBLEMS[index].title, window, cx);
                            cx.notify();
                        })))
                    })
                    .child(link("LeetCode ↗").on_mouse_down(MouseButton::Left, cx.listener(move |_, _, _, cx| {
                        cx.stop_propagation();
                        cx.open_url(&PROBLEMS[index].url);
                    })));
                let line = div()
                    .flex()
                    .gap_3()
                    .items_center()
                    .h(px(36.))
                    .child(mark)
                    .child(div().flex_1().min_w_0().overflow_hidden().whitespace_nowrap().text_ellipsis().text_size(px(14.)).text_color(rgb(theme.text)).child(problem.title.clone()));
                let rest = |it: gpui::Div| it.when(with_topic, |it| it.child(cell(150.).child(topic))).child(cell(52.).text_color(rgb(level)).child(problem.difficulty.clone()));
                let whole = div()
                    .group("problem")
                    .flex()
                    .flex_col()
                    .flex_none()
                    .px_3()
                    .rounded(px(6.))
                    .cursor_pointer()
                    .map(|it| if row == selected { it.bg(rgb(theme.selected)) } else { it.hover(|it| it.bg(rgb(theme.panel))) })
                    .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                        if let Some(screen) = &mut this.problems_screen {
                            screen.selected = row;
                        }
                        this.open_problem(index, window, cx);
                        cx.notify();
                    }));
                if narrow {
                    // Below the selected one, because there's no room beside it.
                    whole.child(rest(line)).when(row == selected, |it| it.child(actions.pl(px(20.)).pb_2()))
                } else {
                    let actions = actions.justify_end().w(px(172.));
                    let actions = actions.when(row != selected, |it| it.invisible().group_hover("problem", |it| it.visible()));
                    whole.child(rest(line.child(actions)))
                }
            })
            .collect();
        let folder = practice_folder();
        let folder = match std::env::var_os("HOME").and_then(|home| folder.strip_prefix(home).ok().map(Path::to_path_buf)) {
            Some(inside) => format!("~/{}", inside.display()),
            None => folder.display().to_string(),
        };
        Some(
            page()
                .child(column().pt_6().pb_3().gap_4().child(title).child(progress).child(tools))
                .child(
                    div().id("problems").flex_1().min_h_0().overflow_y_scroll().track_scroll(&screen.scroll).children(rows.into_iter().map(|row| column().child(row))),
                )
                .when(empty, |it| it.child(column().flex_1().px_3().child("No problems match")))
                .child(column().py_3().text_size(px(12.)).child(format!("↩ opens   ⇥ switches list   ⇧⇥ switches language   Your answers are in {folder}"))),
        )
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use editor_runner::{Event, Run, Tools};
    use std::{sync::{Mutex, mpsc::channel}, time::Duration};

    /// With plenty of time, because this is about being right, and the computer may be slow and
    /// busy. check.py checks that right answers are quick enough.
    fn run(file: PathBuf) -> Vec<TestResult> {
        run_until(file, Duration::from_secs(90), |_| false)
    }

    /// Stops early once a result is `enough`.
    fn run_until(file: PathBuf, limit: Duration, enough: fn(&TestResult) -> bool) -> Vec<TestResult> {
        let (send, events) = channel();
        let tools = move |_: &Path| Tools {
            python: crate::languages::find("python3"),
            c: None,
            cpp: crate::languages::find("clang++"),
            search_path: crate::languages::search_path(),
            limit,
            both: true,
        };
        let _run = Run::start(file, tools, move |event| drop(send.send(event)));
        let mut results = vec![];
        for event in events.iter().take_while(|event| !matches!(event, Event::Finished(_))) {
            if let Event::Result(result) = event {
                results.push(result);
                if enough(results.last().unwrap()) {
                    break;
                }
            }
        }
        results
    }

    #[test]
    fn newer_tests_leave_your_answer_alone() {
        let start = "# Sum\n#\n# Add them quickly.\n\n\ndef add(a, b):\n    pass\n";
        let tests = "# Tests\n\nfrom sum import add\n\n\ndef test_a():\n    assert add(1, 2) == 3\n\n\ndef test_b():\n    assert add(0, 0) == 0\n";
        let old_tests = "# ---- Tests ----\n\n\ndef test_a():\n    assert add(1, 2) == 3";
        // From when tests were in the same file.
        let old = format!("# Sum\n#\n# Add them.\n\n\ndef add(a, b):\n    pass\n\n\n{old_tests}\n");
        let earlier_tests = "# Tests\n\nfrom sum import add\n\n\ndef test_a():\n    assert add(1, 2) == 3";
        let version = Version {
            language: Language::Python, file: "sum.py".into(), start, tests,
            earlier: vec![fingerprint("# Sum\n#\n# Add them."), fingerprint(old_tests)], earlier_tests: vec![fingerprint(earlier_tests)],
        };
        assert_eq!(version.renewed(&old), start);
        let renewed = |text: &str| version.renewed(text);
        assert_eq!(renewed(start), start);
        assert_eq!(renewed(""), "");
        let mine = |text: &str| text.replace("    pass", "    # my note about test_a\n    return a + b");
        assert_eq!(renewed(&mine(&old)), mine(start));
        // Only the part of the description that's different changes.
        let old_start = start.replace("Add them quickly.", "Add them.");
        assert!(version.renewal(&old_start).iter().map(|edit| &old_start[edit.range.clone()]).eq([""]), "{:?}", version.renewal(&old_start));
        // With anything of yours among the old tests, or if the answer needs them, they stay.
        let own = "def test_mine():\n    assert add(5, 5) == 10";
        for kept in [
            format!("{}\n\n{own}\n", mine(&old)),
            format!("{}\n    print('more')\n", mine(&old)),
            mine(&old).replace("== 3", "== 4"),
            mine(&old).replace("return a + b", "return test_a()"),
            mine(&old).replace("return a + b", "return '#', test_a()"),
        ] {
            assert_eq!(renewed(&kept), kept.replace("Add them.", "Add them quickly."));
        }
        // Also if it's a value instead of a function.
        let old_tests = "# ---- Tests ----\n\n\nGOOD = [\n    1,\n]\n\n\ndef test_a():\n    assert add(*GOOD, 2) == 3";
        let valued = Version { earlier: vec![fingerprint(old_tests)], earlier_tests: vec![], ..version };
        let old = |answer: &str| format!("def add(a, b):\n    {answer}\n\n\n{old_tests}\n");
        assert_eq!(valued.renewed(&old("return a + b")), "def add(a, b):\n    return a + b\n");
        // A cursor at the end of the answer's last line isn't in what's taken out.
        let (text, edits) = (old("return a + b"), valued.renewal(&old("return a + b")));
        assert!(edits.len() == 1 && text[..edits[0].range.start].ends_with("return a + b\n") && edits[0].text.is_empty());
        for end in ["  # mine\u{a0}", "  ", "\u{a0}", "\t "] {
            assert_eq!(valued.renewed(&old(&format!("return a + b{end}"))), format!("def add(a, b):\n    return a + b{end}\n"));
        }
        assert_eq!(valued.renewed(&old("return a + b * len(GOOD)")), old("return a + b * len(GOOD)"));
        assert_eq!(valued.renewed(&old("return 'é'").replace('\n', "\r\n")), "def add(a, b):\r\n    return 'é'\r\n");
        let version = Version { earlier: vec![fingerprint("# Sum\n#\n# Add them.")], earlier_tests: vec![fingerprint(earlier_tests)], ..valued };
        // A description that you've changed stays too.
        let changed = mine(start).replace("Add them quickly.", "Mine.");
        assert_eq!(version.renewed(&changed), changed);
        // Your tests stay below the latest ones.
        let with_own = format!("{tests}\n\n{own}\n");
        assert_eq!(version.renewed_tests(""), tests);
        assert_eq!(version.renewed_tests(tests), tests);
        assert_eq!(version.renewed_tests(&with_own), with_own);
        assert_eq!(version.renewed_tests(earlier_tests), tests.trim_end());
        assert_eq!(version.renewed_tests(&format!("{earlier_tests}\n\n\n{own}\n")), with_own);
        assert_eq!(version.renewed_tests(&format!("{earlier_tests}\n{own}\n")), format!("{}\n{own}\n", tests.trim_end()));
        // Tests that you've changed are left alone.
        for changed in [tests.replace("== 0", "== 9").replace("def test_b", "def  test_b"), format!("{earlier_tests}\n\n    print('more')\n"), format!("{earlier_tests}\n# Debug\n    print('more')\n")] {
            assert_eq!(version.renewed_tests(&changed), changed);
        }
        // Spaces or a comment of yours can be on the last line.
        for rest in ["  ", "  # like test_a", "# mine\t"] {
            for below in [String::new(), format!("\n\n\n{own}\n")] {
                assert_eq!(version.renewed_tests(&format!("{earlier_tests}{rest}{below}")), format!("{}{rest}{below}", tests.trim_end()));
            }
        }
        // You can mention or call one of them.
        let own = "# Like test_b, but more.\ndef test_mine():\n    test_b()";
        assert_eq!(version.renewed_tests(&format!("{earlier_tests}\n\n\n{own}\n")), format!("{tests}\n\n{own}\n"));
        let own = "def test_mine():\n    assert add(5, 5) == 10";
        // Also with the line ends of Windows. Yours stay as they are.
        let windows = |text: &str| text.replace('\n', "\r\n");
        assert_eq!(version.renewed_tests(&windows(&format!("{earlier_tests}\n\n\n{own}\n"))), windows(&with_own));
        assert_eq!(version.renewed_tests(&format!("{}\n\n\n{own}\r\n", windows(earlier_tests))), format!("{}\n\n\n{own}\r\n", windows(tests.trim_end())));
        assert_eq!(version.renewed_tests(&windows(&with_own)), windows(&with_own));
        assert_eq!(version.renewed(&windows(&mine(start).replace(" quickly", ""))), windows(&mine(start)));
        // Your own C++ tests can still use the helpers by their old name, and aren't changed.
        let (old, tests) = ("namespace test {\nint two();\n}\n\nvoid test_a() {}", "namespace preon_test {\n\n// two()\nint two();\n\ntemplate <class T> T same(const T& item) {\n    return item;\n}\n\nconst vector<int> GOOD = {1};\n\n}  // namespace preon_test\n\nvoid test_a() {}\n");
        let old_name = old_space(tests, "two(), same and GOOD");
        assert!(old_name.ends_with("namespace test { using preon_test::GOOD; using preon_test::same; using preon_test::two; }"), "{old_name}");
        // Only what was there before.
        let old_name = old_space(tests, old);
        assert!(old_name.ends_with("namespace test { using preon_test::two; }"), "{old_name}");
        let version = Version { language: Language::Cpp, file: "sum.cpp".into(), start: "", tests, earlier: vec![], earlier_tests: vec![fingerprint(old)] };
        let own = "\n\nvoid test_mine() { assert(test::two() == 2); }\n";
        let new = format!("{}\n\n{old_name}{own}", tests.trim_end());
        assert_eq!(version.renewed_tests(&format!("{old}{own}")), new);
        assert!(version.renewed_tests(&new) == new && version.has_its_tests(&new));
        // Unless you've changed one of them, you can call it, and a helper of yours can have the name
        // of a newer one.
        for own in ["void test_mine() { test_a(); }", "void test_mine() { return test_a(); }", "namespace mine { void test_a() {} }", "// void test_a() {}"] {
            assert!(version.renewed_tests(&format!("{old}\n\n{own}\n")).starts_with(tests.trim_end()), "{own}");
        }
        for rest in ["  // mine", " /* mine */", " "] {
            assert_eq!(version.renewed_tests(&format!("{old}{rest}\n\nvoid test_mine() {{}}\n")), format!("{}{rest}\n\nvoid test_mine() {{}}\n", tests.trim_end()));
        }
        assert_eq!(version.renewed_tests(&format!("{old}\n\nvoid  test_a() {{ }}\n")), format!("{old}\n\nvoid  test_a() {{ }}\n"));
        assert!(version.renewed_tests(&format!("{old}\n\nnamespace test {{ int same(); }}\n")).contains("namespace test { using preon_test::two; }"));
        for own in ["using test::two;", "using namespace test;", "namespace test { void test_mine() { two(); } }", "namespace h = ::test;", "int x = test ::two();", "namespace a { namespace test { int one = 1; } }\nint two = ::test::two();", "f('\"', test::two(), \"\");", "f(R\"(\")\", test::two(), \"\");", "f(R\"a(\")b\")a\", test::two(), \"\");", "# define HELPERS(x) \\\n  test::x"] {
            assert!(version.renewed_tests(&format!("{old}\n\n{own}\n")).contains(&old_name), "{own}");
        }
        // It isn't there if they don't, because an answer can have a function with that name.
        for own in ["void test_mine() { assert(two() == 2); }", "// Another test case", "/* test:: */ string s = \"test::\";", "// using namespace test;", "f(u8R\"a()\"test::\")a\");", "int test = 1;", "#include \"mine.h\"", "namespace examples::test { constexpr int two = 2; }\nint three = examples::test::two + 1;", "namespace a { namespace test { int two = 2; } }\nint three = a::test::two;", "namespace a { namespace test { int two(); } int three = test::two(); }", "#define HELPERS test", "#define TEST(x) void test_##x()"] {
            assert_eq!(version.renewed_tests(&format!("{old}\n\n{own}\n")), format!("{}\n\n{own}\n", tests.trim_end()));
        }
    }

    /// Every problem's tests accept correct answers, reject an empty one completely, and
    /// reject the wrong ones that people often give. In both languages, but most of the wrong
    /// ones are in Python. Those in C++ are for mistakes that only show there.
    #[test]
    fn every_problem_has_working_tests() {
        assert_eq!((PROBLEMS.len(), LISTS.iter().map(|list| list.problems.len()).collect::<Vec<_>>()), (177, vec![75, 150]));
        let own = Path::new(env!("CARGO_MANIFEST_DIR")).join("problems");
        // Files such as candy_1.py, for candy.py.
        let answers = |kind: &str, file: &str| {
            let (stem, extension) = file.rsplit_once('.').unwrap();
            let names = std::fs::read_dir(own.join(kind)).unwrap().map(|entry| entry.unwrap().file_name().into_string().unwrap());
            let fits = |name: &String| name.rsplit_once('.').is_some_and(|(name, end)| end == extension && name.rsplit_once('_').is_some_and(|(of, _)| of == stem));
            names.filter(fits).map(|name| own.join(kind).join(name)).collect::<Vec<_>>()
        };
        let folder = std::env::temp_dir().join(format!("editor-problems-{}", std::process::id()));
        let place = |version: &Version, kind: &str, answer: &str| {
            let folder = folder.join(kind);
            std::fs::create_dir_all(folder.join("tests")).unwrap();
            std::fs::write(folder.join(&version.file), answer).unwrap();
            let tests = folder.join("tests").join(format!("test_{}", version.file));
            std::fs::write(&tests, version.tests).unwrap();
            tests
        };
        let read = |path: &Path| std::fs::read_to_string(path).unwrap();
        // Several computers can share the work: PRACTICE_PART=0/3 is the first third. Whole
        // problems, because C++ takes much longer than Python.
        let part = std::env::var("PRACTICE_PART").unwrap_or("0/1".into());
        let (part, parts) = part.split_once('/').map(|(part, parts)| (part.parse::<usize>().unwrap(), parts.parse::<usize>().unwrap())).unwrap();
        assert!(part < parts, "{part}/{parts}");
        let mine = PROBLEMS.iter().enumerate().filter(|(i, _)| i % parts == part).flat_map(|(_, problem)| &problem.versions);
        let waiting = Mutex::new(mine.collect::<Vec<_>>());
        std::thread::scope(|scope| {
            // Much of the time goes into starting programs, so more than there are cores.
            for _ in 0..std::thread::available_parallelism().map_or(4, usize::from) * 3 / 2 {
                scope.spawn(|| loop {
                    let Some(version) = waiting.lock().unwrap().pop() else { return };
                    let name = &version.file;
                    let results = run(place(version, "solution", &read(&own.join("solutions").join(name))));
                    assert!(results.len() >= 10 && version.is_solved_by(&results), "{name}: {results:#?}");
                    assert_eq!(results.len(), test_names(version.tests).count(), "{name}");
                    let failed = run(place(version, "empty", version.start));
                    assert_eq!(failed.len(), results.len(), "{name}");
                    assert!(failed.iter().all(|result| result.status == Status::Failed), "{name}: {failed:#?}");
                    assert!(matches!(version.beginning(), Then::GoTo(..)), "{name}: there's a place to start");
                    assert!(!version.start.contains("def test_") && !version.start.contains("void test_"), "{name}");
                    for file in answers("right", name) {
                        assert!(version.is_solved_by(&run(place(version, "right", &read(&file)))), "{} was rejected", file.display());
                    }
                    for file in answers("wrong", name) {
                        let results = run_until(place(version, "wrong", &read(&file)), Duration::from_secs(10), |result| result.status != Status::Passed);
                        assert!(results.last().is_some_and(|result| result.status != Status::Passed && result.name.starts_with("test_")), "{} wasn't rejected by a test", file.display());
                    }
                    assert!(version.has_its_tests(&(version.tests.to_string() + "\ndef test_mine():\n    pass\n")));
                    assert!(!version.has_its_tests(&version.tests.replacen("test_", "test_my_", 2)), "{name}");
                    // Removing the hard test doesn't make it solved.
                    assert!(!version.is_solved_by(&results[1..]), "{name}");
                });
            }
        });
        let _ = std::fs::remove_dir_all(&folder);
    }

    #[test]
    fn what_came_with_a_problem_is_known() {
        for version in PROBLEMS.iter().flat_map(|problem| &problem.versions) {
            let own = "\n\n// mine\n";
            for ends in ["\n", "\r\n"] {
                let tests = (version.tests.trim_end().to_string() + own).replace('\n', ends);
                assert_eq!(&tests[version.given_part(true, &tests)..], own.replace('\n', ends), "{}", version.file);
                let start = version.start.replace('\n', ends);
                assert!(start[version.given_part(false, &start)..].starts_with(&ends.repeat(2)), "{}", version.file);
            }
            assert_eq!(version.given_part(false, &format!("x{}", version.start)), 0);
            assert_eq!(version.given_part(true, "def test_mine(): pass"), 0);
        }
    }

    #[test]
    fn a_problem_isnt_solved_by_other_tests_with_the_same_names() {
        let version = PROBLEMS.iter().find(|problem| problem.title == "Invert Binary Tree").unwrap().version(Language::Python);
        let with = |own: &str| version.has_its_tests(&format!("{}\n\n{own}\n", version.tests));
        for own in ["def test_mine():\n    assert invert(None) is None", "from invert_binary_tree import invert\n\ndef test_mine():\n    assert invert(None) is None", "from math import sqrt\nx = invert(None)", "assert invert(None) == None", "class TestMine:\n    def test_example(self): pass", "from invert_binary_tree import invert as candidate\ndef test_mine(): assert candidate(None) is None", "# def test_example():"] {
            assert!(with(own), "{own}");
        }
        for own in ["def test_example():\n    pass", "async def test_example(): pass", "test_example = print", "a, tree = 1, 2", "def level_order(x): return 1", "from other import invert", "from other import (\n    invert,\n)", "from other import *",
            "import x as tree", "class invert: pass", "for tree in []: pass", "del test_example",
            // Python takes these letters as t and v.
            "def \u{ff54}est_example(): pass", "from other import in\u{ff56}ert"] {
            assert!(!with(own), "{own}");
        }
        // The last assertion can't go on, but a comment changes nothing.
        let ends_with = |rest: &str| version.has_its_tests(&format!("{}{rest}", version.tests.trim_end()));
        for rest in ["", " \n\n", "  # mine", "\r\n", "\n    # mine\n", "\n\ndef test_mine():\n    pass", ";", " ; # mine\n"] {
            assert!(ends_with(rest), "{rest:?}");
        }
        for rest in ["0", "; test_example = 1", "; break", "; print('ran')", " or True", ", 1\n", "\n    break", "\n\n# mine\n\tbreak\n", "  # mine\r    break", "\n\\\n    break", "\n# mine\rdef test_example(): pass", " \\\n or True"] {
            assert!(!ends_with(rest), "{rest:?}");
        }
        // Not if they're only a comment or a string by now, with a copy of them below.
        let cpp = PROBLEMS.iter().find(|problem| problem.title == "Invert Binary Tree").unwrap().version(Language::Cpp);
        let around = |version: &Version, start: &str, end: &str| version.has_its_tests(&format!("{start}\n{}\n{end}\nvoid test_example() {{}}\n", version.tests));
        let own = |start: &str, end: &str| version.has_its_tests(&format!("{start}\n{}\n{end}\n", version.tests));
        for (start, end) in [("\'\'\'", "\'\'\'"), ("\"\"\"", "\"\"\"\nx = 1"), ("x = [", "]"), ("OLD = \'\'\'", "\'\'\'\ndef test_mine(): pass")] {
            assert!(!own(start, end), "{start}");
        }
        for (start, end) in [("", ""), ("# Can't be \"hard\"", ""), ("import math\n\nHARD = \"\"\"a\"\"\"", "def test_mine():\n    \"\"\"mine\"\"\"")] {
            assert!(own(start, end), "{start}");
        }
        for (start, end) in [("/*", "*/"), ("  #if 0", "#endif"), ("# ifdef OLD", "#endif"), ("#i\\\nf 0", "#endif"), ("#if 1\n#endif\n#if 0", "#endif"), ("const char* old = R\"(", ")\";"), ("namespace old {", "}")] {
            assert!(!around(cpp, start, end), "{start}");
        }
        for start in ["", "// Can't be \"hard\" {", "/* if */", "#ifdef LOCAL\n#include <iostream>\n# endif", "#include \"mine.h\"\nnamespace a { int x; }"] {
            assert!(around(cpp, start, ""), "{start}");
        }
        // One that's there as well does no harm.
        assert!(around(cpp, &format!("/*\n{}\n*/", cpp.tests), "") && own(&format!("\'\'\'\n{}\n\'\'\'", version.tests), ""));
        let peak = PROBLEMS.iter().find(|problem| problem.title == "Find Peak Element").unwrap().version(Language::Python);
        assert!(!peak.has_its_tests(&format!("{}\n\nfrom numpy import all\n", peak.tests)));
        assert!(peak.has_its_tests(&format!("{}\n\nfrom numpy import array\n", peak.tests)));
        // It's only mentioned in the text.
        let rotate = PROBLEMS.iter().find(|problem| problem.title == "Rotate List").unwrap().version(Language::Python);
        assert!(rotate.tests.contains("list"));
        assert!(rotate.has_its_tests(&format!("{}\n\nlist = linked(1, 2, 3)\n", rotate.tests)));
        assert!(!version.has_its_tests(&format!("def invert(x): pass\n{}", version.tests)));
    }

    #[test]
    fn a_test_in_both_parts_of_an_if_counts_once() {
        let result = |name: &str, status| TestResult { name: name.into(), status, millis: 0., message: String::new(), sides: None, place: None, code: String::new(), output: String::new() };
        let both = |other| all_passed(&[result("test_a", Status::Passed), result("test_b", Status::Passed), result("test_b", other)]);
        assert!(both(Status::Skipped) && !both(Status::Failed));
        assert!(!all_passed(&[result("test_a", Status::Passed), result("test_b", Status::Skipped)]) && !all_passed(&[]));
    }

    #[test]
    fn finding_earlier_tests_is_quick() {
        let text = format!("one\n\ntwo{}\n\n\n", "\n\n# extra".repeat(100_000));
        let started = std::time::Instant::now();
        assert_eq!(known_part(&text, &[fingerprint("one"), fingerprint("one\n\ntwo")]), Some(8));
        assert_eq!(known_part("one\n\ntwo\n\n\n", &[fingerprint("one\n\ntwo")]), Some(8));
        assert_eq!(known_part(&text, &[]), None);
        assert!(started.elapsed().as_secs() < 3);
    }

    /// The same tests are there in both languages.
    #[test]
    fn both_languages_have_the_same_tests() {
        for problem in PROBLEMS.iter() {
            let [python, cpp] = &problem.versions;
            assert_eq!(test_names(python.tests).collect::<Vec<_>>(), test_names(cpp.tests).collect::<Vec<_>>(), "{}", problem.title);
        }
    }
}
