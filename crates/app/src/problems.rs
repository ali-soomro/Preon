//! The Problems tab: practice problems, and which of them you've solved.

use crate::{files, keymap::{self, Command}, look::look, paint::*, settings_screen::data_folder, workspace::*};
use editor_core::{Document, Edit, Motion, Position};
use editor_runner::{Status, TestResult};
use gpui::{Context, MouseButton, ScrollHandle, Window, div, prelude::*, px, rgb};
use serde_json::{Map, Value};
use std::{
    collections::HashSet,
    path::{Path, PathBuf},
    sync::LazyLock,
};

struct Problem {
    title: String,
    /// The name of its file, which also identifies it.
    file: String,
    difficulty: String,
    url: String,
    /// The file as it is before you start.
    start: &'static str,
    /// Fingerprints of the descriptions and tests that it had in earlier versions.
    earlier: Vec<String>,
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
    let starts: &[(&str, &'static str)] = include!("../problems/files.rs");
    let items = DATA["problems"].as_array().into_iter().flatten();
    items
        .zip(starts)
        .map(|(item, (file, start))| Problem {
            title: text_of(&item["title"]),
            file: file.to_string(),
            difficulty: text_of(&item["difficulty"]),
            url: text_of(&item["url"]),
            start,
            earlier: item["earlier"].as_array().into_iter().flatten().map(text_of).collect(),
        })
        .collect()
});

static LISTS: LazyLock<Vec<List>> = LazyLock::new(|| {
    let position = |file: &Value| PROBLEMS.iter().position(|problem| Some(problem.file.as_str()) == file.as_str());
    let lists = DATA["lists"].as_array().into_iter().flatten();
    lists
        .map(|list| List {
            name: text_of(&list["name"]),
            problems: list["problems"].as_array().into_iter().flatten().filter_map(|item| Some((position(&item[0])?, text_of(&item[1])))).collect(),
        })
        .collect()
});

const TESTS: &str = "# ---- Tests ----";

/// The same as in build.py (FNV-1a).
fn fingerprint(text: &str) -> String {
    let number = text.bytes().fold(0xcbf29ce484222325u64, |number, byte| (number ^ byte as u64).wrapping_mul(0x100000001b3));
    format!("{number:016x}")
}

/// How long the description at the top is.
fn description(text: &str) -> usize {
    let lines = text.split_inclusive('\n').take_while(|line| line.starts_with('#'));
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

/// Whether an open file is this one. Open files have their real path, without links.
fn is_same(open: &Path, path: &Path) -> bool {
    open.file_name() == path.file_name() && std::fs::canonicalize(path).is_ok_and(|path| path == open)
}

/// Remembers which list you were in.
fn list_file() -> PathBuf {
    data_folder().join("problem-list.json")
}

fn last_list() -> usize {
    let name = std::fs::read_to_string(list_file()).ok().and_then(|text| serde_json::from_str::<String>(&text).ok());
    LISTS.iter().position(|list| Some(&list.name) == name.as_ref()).unwrap_or(0)
}

fn progress_file() -> PathBuf {
    keymap::folder().join("progress.json")
}

fn solved() -> Result<Map<String, Value>, String> {
    match std::fs::read_to_string(progress_file()) {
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

impl Problem {
    fn path(&self) -> PathBuf {
        practice_folder().join(&self.file)
    }

    fn progress(&self, solved: &Map<String, Value>) -> Progress {
        if solved.contains_key(&self.file) {
            return Progress::Solved;
        }
        if self.is_written() { Progress::Started } else { Progress::New }
    }

    fn is_written(&self) -> bool {
        std::fs::read_to_string(self.path()).is_ok_and(|text| self.renewed(&text) != self.start)
    }

    /// What has to change to give a file that you've started the latest description and tests.
    /// Only sections that are exactly what the editor once wrote are replaced, so your code,
    /// your own tests and anything you changed stay as they are.
    fn renewal(&self, text: &str) -> Vec<Edit> {
        let known = |section: &str| self.earlier.contains(&fingerprint(section));
        let mut edits = vec![];
        let top = description(text);
        if known(&text[..top]) {
            edits.push(Edit { range: 0..top, text: self.start[..description(self.start)].into() });
        }
        if let (Some(at), Some(new)) = (text.find(TESTS), self.start.find(TESTS)) {
            let (section, new) = (&text[at..], self.start[new..].trim_end());
            // Your own tests can follow after two empty lines.
            let ends = section.match_indices("\n\n\n").map(|(end, _)| end).chain([section.trim_end().len()]);
            // The latest tests can begin with all the earlier ones.
            let end = ends.filter(|end| known(&section[..*end])).max();
            // If what follows has one of the latest tests, it isn't all yours: one was changed.
            let names = |text: &str| text.split(|c: char| !c.is_alphanumeric() && c != '_').filter(|word| word.starts_with("test_")).map(str::to_string).collect::<HashSet<_>>();
            let end = end.filter(|end| names(&section[*end..]).is_disjoint(&names(new)));
            if let Some(end) = end.filter(|_| !section.starts_with(new)) {
                edits.push(Edit { range: at..at + end, text: new.into() });
            }
        }
        edits
    }

    fn renewed(&self, text: &str) -> String {
        let mut text = text.to_string();
        for edit in self.renewal(&text).into_iter().rev() {
            text.replace_range(edit.range, &edit.text);
        }
        text
    }

    /// Where you start writing.
    fn beginning(&self) -> Then {
        match self.start.lines().position(|line| line.trim() == "pass") {
            Some(line) => Then::GoTo(Position { line, utf16: 0 }, Some(Motion::LineEnd)),
            None => Then::Show,
        }
    }

    /// Keeps a copy of an answer in a folder of its own.
    fn keep(&self, answer: &str) -> std::io::Result<PathBuf> {
        let folder = practice_folder().join("old answers");
        std::fs::create_dir_all(&folder)?;
        let name = self.file.trim_end_matches(".py");
        let path = (1..).map(|i| folder.join(format!("{name}_{i}.py"))).find(|path| !path.exists()).unwrap();
        files::write(&path, None, std::iter::once(answer))?;
        Ok(path)
    }

    /// Whether the tests it came with are all still there, exactly as they were. Adding your
    /// own at the end is fine.
    fn has_its_tests(&self, text: &str) -> bool {
        let tests = self.start.split_once(TESTS).map_or(self.start, |(_, tests)| tests);
        text.replace("\r\n", "\n").contains(tests.trim())
    }

    /// Whether these results mean it's solved: all the tests it came with have passed, so
    /// removing one that fails doesn't count.
    fn is_solved_by(&self, results: &[TestResult]) -> bool {
        let passed: HashSet<&str> = results.iter().filter(|result| result.status == Status::Passed).map(|result| result.name.as_str()).collect();
        let mut tests = self.start.lines().filter_map(|line| line.strip_prefix("def test_")?.split_once('(')).map(|(name, _)| format!("test_{name}"));
        results.iter().all(|result| result.status == Status::Passed) && tests.all(|name| passed.contains(name.as_str()))
    }
}

impl ProblemsScreen {
    fn refresh(&mut self) {
        let solved = solved().unwrap_or_default();
        self.progress = PROBLEMS.iter().map(|problem| problem.progress(&solved)).collect();
        self.written = PROBLEMS.iter().map(Problem::is_written).collect();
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
        let (path, name) = (list_file(), serde_json::to_string(&LISTS[list].name).unwrap());
        // If this fails, it just opens with the first list next time.
        let _ = std::fs::create_dir_all(data_folder()).and_then(|()| files::write(&path, files::stamp(&path), std::iter::once(name.as_str())).map(drop));
    }
}

impl Workspace {
    pub(crate) fn open_problems(&mut self) {
        self.close_popups();
        self.find.focus = None;
        let screen = self.problems_screen.get_or_insert_with(|| ProblemsScreen {
            list: last_list(),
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
            Command::New | Command::Open | Command::Quit | Command::Settings | Command::Keybindings => return false,
            Command::Goto | Command::GotoCommand | Command::GotoFolder | Command::ZoomIn | Command::ZoomOut | Command::ZoomReset => return false,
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
            Command::Outdent => screen.show_list((screen.list + LISTS.len() - 1) % LISTS.len()),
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
        let problem = &PROBLEMS[index];
        let path = problem.path();
        let mut then = Then::Show;
        // Never over an answer you've already started.
        if !path.exists() {
            let created = std::fs::create_dir_all(practice_folder())
                .and_then(|()| files::write(&path, None, std::iter::once(problem.start)));
            if let Err(error) = created {
                self.message = format!("Couldn't create {}: {error}", path.display());
                return;
            }
            then = problem.beginning();
        } else if !self.tabs.iter().any(|tab| tab.path.as_deref().is_some_and(|open| is_same(open, &path))) {
            // If this fails, the older tests still work.
            let found = files::stamp(&path);
            if let Ok(text) = std::fs::read_to_string(&path) {
                let new = problem.renewed(&text);
                if new != text {
                    let _ = files::write(&path, found, std::iter::once(new.as_str()));
                }
            }
        }
        if self.folder.is_none() {
            self.folder = Some(practice_folder());
        }
        self.open_then(path, then, window, cx);
    }

    /// Puts a problem back as it was, after keeping a copy of your answer. It stays ticked off.
    pub fn start_over(&mut self, title: &str, window: &mut Window, cx: &mut Context<Self>) {
        let Some(problem) = PROBLEMS.iter().find(|problem| problem.title == title) else { return };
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
            None => std::fs::read_to_string(&path),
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

    /// Gives the problem that's in front its latest tests, before they run.
    pub(crate) fn renew_tests(&mut self) {
        let Some(path) = self.tab().path.clone() else { return };
        let Some(problem) = PROBLEMS.iter().find(|problem| is_same(&path, &problem.path())) else { return };
        let edits = problem.renewal(&self.tab().document.snapshot().to_string());
        if !edits.is_empty() {
            let index = self.active;
            self.tab_mut().document.edit(edits);
            self.changed(index);
        }
    }

    /// Ticks off a problem once its tests pass.
    pub(crate) fn check_solved(&mut self, file: &Path, results: &[TestResult]) {
        let folder = std::fs::canonicalize(practice_folder()).unwrap_or(practice_folder());
        let problem = PROBLEMS.iter().find(|problem| folder.join(&problem.file) == file);
        let Some(problem) = problem.filter(|problem| problem.is_solved_by(results)) else { return };
        if !std::fs::read_to_string(file).is_ok_and(|text| problem.has_its_tests(&text)) {
            self.message = "All passed, but its own tests were changed, so it isn't ticked off".into();
            return;
        }
        match mark_solved(&problem.file) {
            Ok(true) => {
                // The list you're in, unless this problem is only in another one.
                let has = |list: &&List| list.problems.iter().any(|(index, _)| std::ptr::eq(&PROBLEMS[*index], problem));
                let list = Some(&LISTS[last_list()]).filter(has).or_else(|| LISTS.iter().find(has)).unwrap_or(&LISTS[0]);
                let count = solved().map_or(0, |all| list.problems.iter().filter(|(index, _)| all.contains_key(&PROBLEMS[*index].file)).count());
                self.message = format!("{} solved! That's {count} of {} in {}.", problem.title, list.problems.len(), list.name);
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

    pub(crate) fn render_problems(&self, cx: &mut Context<Self>) -> Option<impl IntoElement + use<>> {
        let screen = self.problems_screen.as_ref().filter(|_| self.front == Some(Page::Problems))?;
        let theme = &look().theme;
        let (count, total) = (screen.solved_count(screen.list), LISTS[screen.list].problems.len());
        let lists = LISTS.iter().enumerate().map(|(i, list)| {
            button(list.name.clone(), i == screen.list).on_mouse_down(MouseButton::Left, cx.listener(move |this, _, _, cx| {
                if let Some(screen) = &mut this.problems_screen {
                    screen.show_list(i);
                }
                cx.notify();
            }))
        });
        let top = div()
            .flex()
            .gap_4()
            .items_center()
            .px_4()
            .pt_3()
            .pb_2()
            .child(div().flex().gap_1().text_size(px(15.)).children(lists))
            .child(render_box(&screen.search, true, &cx.entity()).flex_1().min_w_0().overflow_hidden().bg(rgb(theme.panel)))
            .child(div().text_color(rgb(theme.passed)).child(format!("{count} of {total} solved")));
        let bar = div().mx_4().mb_2().h(px(4.)).bg(rgb(theme.panel)).child(
            div().h(px(4.)).w(gpui::relative(count as f32 / total as f32)).bg(rgb(theme.passed)),
        );
        let shown = screen.shown();
        let selected = screen.selected.min(shown.len().saturating_sub(1));
        let empty = shown.is_empty();
        let cell = |width: f32| div().w(px(width)).flex_none().overflow_hidden().whitespace_nowrap();
        let rows: Vec<_> = shown
            .into_iter()
            .enumerate()
            .map(|(row, (index, topic))| {
                let problem = &PROBLEMS[index];
                let (mark, tint) = match screen.progress[index] {
                    Progress::New => ("○", theme.dim),
                    Progress::Started => ("●", theme.accent),
                    Progress::Solved => ("✓", theme.passed),
                };
                let level = match problem.difficulty.as_str() {
                    "Easy" => theme.passed,
                    "Medium" => theme.accent,
                    _ => theme.failed,
                };
                div()
                    .flex()
                    .gap_4()
                    .items_center()
                    .px_4()
                    .py_1()
                    .when(row == selected, |it| it.bg(rgb(theme.selected)))
                    .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                        if let Some(screen) = &mut this.problems_screen {
                            screen.selected = row;
                        }
                        this.open_problem(index, window, cx);
                        cx.notify();
                    }))
                    .child(cell(16.).text_color(rgb(tint)).child(mark))
                    .child(div().flex_1().min_w_0().overflow_hidden().whitespace_nowrap().text_color(rgb(theme.text)).child(problem.title.clone()))
                    .child(cell(190.).child(topic))
                    .child(cell(60.).text_color(rgb(level)).child(problem.difficulty.clone()))
                    .when(screen.written[index], |it| {
                        it.child(button("Start over", false).on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                            cx.stop_propagation();
                            this.start_over(&PROBLEMS[index].title, window, cx);
                            cx.notify();
                        })))
                    })
                    .child(button("LeetCode ↗", false).on_mouse_down(MouseButton::Left, cx.listener(move |_, _, _, cx| {
                        cx.stop_propagation();
                        cx.open_url(&PROBLEMS[index].url);
                    })))
            })
            .collect();
        Some(
            div()
                .flex()
                .flex_col()
                .flex_1()
                .min_h_0()
                .child(top)
                .child(bar)
                .child(div().id("problems").flex_1().min_h_0().overflow_y_scroll().track_scroll(&screen.scroll).children(rows))
                .when(empty, |it| it.child(div().px_4().py_4().child("No problems match")))
                .child(div().px_4().py_2().child(format!("Tab switches lists. Your answers are in {}", practice_folder().display()))),
        )
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use editor_runner::{Event, Run, Tools};
    use std::{sync::{Mutex, mpsc::channel}, time::Duration};

    fn run(file: PathBuf) -> Vec<TestResult> {
        run_until(file, |_| false)
    }

    /// Stops early once a result is `enough`.
    fn run_until(file: PathBuf, enough: fn(&TestResult) -> bool) -> Vec<TestResult> {
        let (send, events) = channel();
        let tools = |_: &Path| Tools {
            python: crate::languages::find("python3"),
            c: None,
            cpp: None,
            search_path: crate::languages::search_path(),
            limit: Duration::from_secs(10),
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
        let new = "# Sum\n#\n# Add them quickly.\n\n\ndef add(a, b):\n    pass\n\n\n# ---- Tests ----\n\n\ndef test_a():\n    assert add(1, 2) == 3\n\n\ndef test_b():\n    assert add(0, 0) == 0\n";
        let old = "# Sum\n#\n# Add them.\n\n\ndef add(a, b):\n    pass\n\n\n# ---- Tests ----\n\n\ndef test_a():\n    assert add(1, 2) == 3\n";
        let tests = |text: &str| text[text.find(TESTS).unwrap()..].trim_end().to_string();
        let problem = Problem {
            title: "Sum".into(), file: "sum.py".into(), difficulty: "Easy".into(), url: String::new(), start: Box::leak(new.to_string().into_boxed_str()),
            earlier: vec![fingerprint("# Sum\n#\n# Add them."), fingerprint(&tests(old))],
        };
        assert_eq!(problem.renewed(old), new);
        assert_eq!(problem.renewed(new), new);
        let mine = |text: &str| text.replace("    pass", "    # my note\n    return a + b");
        assert_eq!(problem.renewed(&mine(old)), mine(new));
        // Tests of your own stay at the end.
        let own = "\n\ndef test_mine():\n    assert add(5, 5) == 10\n";
        assert_eq!(problem.renewed(&(mine(old) + own)), mine(new) + own);
        assert_eq!(problem.renewed(&(mine(new) + own)), mine(new) + own);
        // Tests that you've changed are left alone, and so is a description.
        let changed = mine(old).replace("== 3", "== 4").replace("Add them.", "Mine.");
        assert_eq!(problem.renewed(&changed), changed);
        assert_eq!(problem.renewed(""), "");
        // Also if the changed one is among those that were added later.
        let changed = mine(new).replace("== 0", "== 9").replace("def test_b", "def  test_b");
        assert_eq!(problem.renewed(&changed), changed);
    }

    /// Every problem's tests accept correct answers, reject an empty one completely, and
    /// reject the wrong ones that people often give.
    #[test]
    fn every_problem_has_working_tests() {
        assert_eq!((PROBLEMS.len(), LISTS.iter().map(|list| list.problems.len()).collect::<Vec<_>>()), (177, vec![75, 150]));
        let own = Path::new(env!("CARGO_MANIFEST_DIR")).join("problems");
        // Files such as candy_1.py, for candy.py.
        let answers = |kind: &str, stem: &str| {
            let names = std::fs::read_dir(own.join(kind)).unwrap().map(|entry| entry.unwrap().file_name().into_string().unwrap());
            names.filter(|name| name.trim_end_matches(".py").rsplit_once('_').is_some_and(|(of, _)| of == stem)).map(|name| own.join(kind).join(name)).collect::<Vec<_>>()
        };
        let folder = std::env::temp_dir().join(format!("editor-problems-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let waiting = Mutex::new(PROBLEMS.iter().collect::<Vec<_>>());
        std::thread::scope(|scope| {
            for _ in 0..8 {
                scope.spawn(|| loop {
                    let Some(problem) = waiting.lock().unwrap().pop() else { return };
                    let results = run(own.join("solutions").join(&problem.file));
                    assert!(results.len() >= 4 && problem.is_solved_by(&results), "{}: {results:#?}", problem.title);
                    let empty = folder.join(&problem.file);
                    std::fs::write(&empty, problem.start).unwrap();
                    let failed = run(empty);
                    assert_eq!(failed.len(), results.len(), "{}", problem.title);
                    assert!(failed.iter().all(|result| result.status == Status::Failed), "{}: {failed:#?}", problem.title);
                    let stem = problem.file.trim_end_matches(".py");
                    for file in answers("right", stem) {
                        assert!(problem.is_solved_by(&run(file.clone())), "{} was rejected", file.display());
                    }
                    for file in answers("wrong", stem) {
                        let results = run_until(file.clone(), |result| result.status != Status::Passed);
                        assert!(results.last().is_some_and(|result| result.status != Status::Passed), "{} was accepted", file.display());
                    }
                    assert!(problem.has_its_tests(&(problem.start.to_string() + "\ndef test_mine():\n    pass\n")));
                    assert!(!problem.has_its_tests(&problem.start.replacen("    assert ", "    print(", 1)) || !problem.start.contains("    assert "));
                    // Removing the hard test doesn't make it solved.
                    assert!(!problem.is_solved_by(&results[1..]), "{}", problem.title);
                });
            }
        });
    }
}
