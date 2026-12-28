//! Running tests with one key, and the panel that shows the results.

use crate::{files::{self, Stamp}, languages, look::look, paint::*, problems, workspace::*};
use editor_core::{Motion, Position};
use editor_runner::{Event, Run, Status, TestResult, Tools, can_run};
use futures::{StreamExt, channel::mpsc};
use gpui::{Context, MouseButton, ScrollHandle, Window, div, prelude::*, px, rgb};
use std::{
    path::{Path, PathBuf},
    time::{Duration, Instant},
};

/// How long one test may take.
const LIMIT: Duration = Duration::from_secs(10);

#[derive(Default)]
pub(crate) struct Tests {
    pub(crate) open: bool,
    /// Dropping this stops the run.
    run: Option<Run>,
    /// Tells apart results of this run from those of an earlier one.
    number: u64,
    /// Failures first.
    pub(crate) results: Vec<TestResult>,
    /// In which order they arrived, for each of them.
    order: Vec<usize>,
    file: PathBuf,
    /// The text of the open files when the run started, to find its lines again after you've typed.
    texts: Vec<(PathBuf, editor_core::Rope)>,
    /// The version of that file when the run started.
    stamp: Option<Stamp>,
    progress: String,
    note: String,
    started: Option<Instant>,
    took: Duration,
    selected: Option<usize>,
    scroll: ScrollHandle,
    /// Run this as soon as everything is saved.
    pub(crate) after_saving: Option<PathBuf>,
}

/// Where a line is after changes above or below it. One that was changed itself is still near there.
fn line_now(line: usize, then: &editor_core::Rope, now: &editor_core::Rope) -> usize {
    let (old, new) = (then.len_lines(), now.len_lines());
    let above = then.lines().zip(now.lines()).take_while(|(a, b)| a == b).count();
    if line < above {
        return line;
    }
    let below = (1..=old.min(new) - above.min(old.min(new))).take_while(|back| then.line(old - back) == now.line(new - back)).count();
    if line + below >= old {
        return line + new - old;
    }
    // Between two changes: the nearest line with the same text.
    let last = (new - below).saturating_sub(1);
    let same = (above..=last).filter(|other| *other < new && now.line(*other) == then.line(line) && then.line(line).len_chars() > 1);
    same.min_by_key(|other| other.abs_diff(line)).unwrap_or(line.min(last))
}

impl Tests {
    /// The failures come first. After anything else, it starts with the first of them.
    fn next_failure(&self) -> Option<usize> {
        let failures = self.results.iter().filter(|result| result.status == Status::Failed).count();
        let next = self.selected.filter(|selected| *selected < failures).map_or(0, |selected| (selected + 1) % failures);
        (failures > 0).then_some(next)
    }

    /// Where a result of this run is by now.
    fn find(&self, number: u64, order: usize) -> Option<usize> {
        self.order.iter().position(|other| *other == order).filter(|_| self.number == number)
    }

    fn add(&mut self, result: TestResult) {
        let failed = result.status == Status::Failed;
        let failures = self.results.iter().filter(|result| result.status == Status::Failed).count();
        let at = if failed { failures } else { self.results.len() };
        self.results.insert(at, result);
        self.order.insert(at, self.order.len());
        // It moves down with the others.
        self.selected = self.selected.map(|selected| selected + usize::from(selected >= at));
    }
}

fn tools(file: &Path) -> Tools {
    // A project's own Python comes first, because it has the project's packages.
    let own = file.ancestors().skip(1).flat_map(|folder| {
        [".venv", "venv"].map(|name| folder.join(name).join("bin/python"))
    });
    Tools {
        python: own.into_iter().find(|python| python.is_file()).or_else(|| languages::find("python3")),
        c: languages::find("clang"),
        cpp: languages::find("clang++"),
        search_path: languages::search_path(),
        limit: LIMIT,
        both: problems::has_tests_for_a_problem(file),
    }
}

impl Workspace {
    /// Saves everything, then runs the tests that belong to the current file.
    pub(crate) fn run_tests(&mut self, window: &mut Window, cx: &mut Context<Self>) {
        let Some(path) = self.tab().path.clone() else {
            self.message = "Save this file first, so it can be run".into();
            return;
        };
        if !can_run(&path) {
            self.message = "Only Python, C and C++ files can be run so far".into();
            return;
        }
        let Some(file) = self.prepared(path, cx) else { return };
        self.save_and_run(file, window, cx);
    }

    /// The file whose tests to run for this one, with its problem's latest tests if it has one.
    fn prepared(&mut self, path: PathBuf, cx: &mut Context<Self>) -> Option<PathBuf> {
        match self.prepare_tests(&path, cx) {
            Ok(tests) => Some(tests.unwrap_or(path)),
            Err(error) => {
                self.message = format!("Couldn't prepare the tests: {error}");
                None
            }
        }
    }

    /// Called whenever a save has finished.
    pub(crate) fn run_if_saved(&mut self, cx: &mut Context<Self>) {
        if self.tabs.iter().any(|tab| tab.saving.is_some() || (tab.path.is_some() && tab.document.is_modified())) {
            return;
        }
        let Some(file) = self.tests.after_saving.take() else { return };
        // The panel mustn't open over the line you're working on.
        if !self.tests.open {
            self.tab_mut().reveal = true;
        }
        let (send, mut events) = mpsc::unbounded();
        let tests = &mut self.tests;
        tests.number += 1;
        tests.open = true;
        tests.results.clear();
        tests.order.clear();
        tests.note.clear();
        tests.selected = None;
        tests.progress = "Starting".into();
        tests.started = Some(Instant::now());
        tests.file = file.clone();
        tests.stamp = files::stamp(&file);
        tests.texts = self.tabs.iter().filter_map(|tab| Some((tab.path.clone()?, tab.document.snapshot()))).collect();
        let number = tests.number;
        // Replacing the old run stops it.
        tests.run = Some(Run::start(file, tools, move |event| {
            let _ = send.unbounded_send(event);
        }));
        cx.spawn(async move |this, cx| {
            while let Some(event) = events.next().await {
                let current = this.update(cx, |this, cx| {
                    let current = this.tests.number == number;
                    if current {
                        this.test_event(event);
                        cx.notify();
                    }
                    current
                });
                if !current.unwrap_or(false) {
                    break;
                }
            }
        })
        .detach();
    }

    fn test_event(&mut self, event: Event) {
        let tests = &mut self.tests;
        match event {
            Event::File(file) => {
                if tests.file != file {
                    tests.stamp = None;
                }
                tests.file = file;
            }
            Event::Progress(what) => tests.progress = what,
            Event::Result(result) => tests.add(result),
            Event::Finished(note) => {
                tests.run = None;
                tests.note = note;
                tests.took = tests.started.take().map_or(Duration::ZERO, |started| started.elapsed());
                // Something is written in the note if not everything was run.
                // And it only says something about these tests if they're still the same.
                if tests.note.is_empty() && tests.stamp.is_some() && files::stamp(&tests.file) == tests.stamp {
                    let (file, results) = (tests.file.clone(), tests.results.clone());
                    self.check_solved(&file, &results);
                }
            }
        }
    }

    /// Leaves nothing behind when the editor quits.
    pub(crate) fn end_tests(&mut self) {
        self.tests.run = None;
    }

    pub(crate) fn stop_tests(&mut self) {
        self.tests.after_saving = None;
        match &self.tests.run {
            Some(run) => run.stop(),
            None => self.message = "Nothing is running".into(),
        }
    }

    pub(crate) fn next_failure(&mut self, window: &mut Window, cx: &mut Context<Self>) {
        match self.tests.next_failure() {
            Some(next) => self.show_result(next, window, cx),
            None => self.message = "No failed tests".into(),
        }
    }

    fn show_result(&mut self, index: usize, window: &mut Window, cx: &mut Context<Self>) {
        let Some(result) = self.tests.results.get(index) else { return };
        self.tests.selected = Some(index);
        self.tests.open = true;
        self.tests.scroll.scroll_to_item(index);
        if let Some((path, line)) = result.place.clone() {
            let then = self.tests.texts.iter().find(|(other, _)| *other == path);
            let now = self.tabs.iter().find(|tab| tab.path.as_ref() == Some(&path));
            let line = line.saturating_sub(1);
            let line = then.zip(now).map_or(line, |((_, then), now)| line_now(line, then, &now.document.snapshot()));
            let position = Position { line, utf16: 0 };
            self.open_then(path, Then::GoTo(position, Some(Motion::LineStart)), window, cx);
        }
        cx.notify();
    }

    /// For tests and the status line: "2 passed, 1 failed".
    pub fn test_summary(&self) -> String {
        let count = |status| self.tests.results.iter().filter(|result| result.status == status).count();
        let (passed, failed, skipped) = (count(Status::Passed), count(Status::Failed), count(Status::Skipped));
        let mut parts = vec![];
        if failed > 0 {
            parts.push(format!("{failed} failed"));
        }
        if passed > 0 || failed == 0 {
            parts.push(format!("{passed} passed"));
        }
        if skipped > 0 {
            parts.push(format!("{skipped} skipped"));
        }
        parts.join(", ")
    }
    pub fn tests_running(&self) -> bool {
        self.tests.run.is_some() || self.tests.after_saving.is_some()
    }
    pub fn is_panel_open(&self) -> bool {
        self.tests.open
    }
    pub fn test_results(&self) -> &[TestResult] {
        &self.tests.results
    }

    pub(crate) fn render_tests(&self, cx: &mut Context<Self>) -> Option<impl IntoElement + use<>> {
        let tests = &self.tests;
        if !tests.open {
            return None;
        }
        let failed = tests.results.iter().any(|result| result.status == Status::Failed);
        let running = tests.run.is_some();
        let tint = if failed { look().theme.failed } else if running || tests.results.is_empty() { look().theme.text } else { look().theme.passed };
        let summary = match (running, tests.results.is_empty()) {
            (true, true) => format!("{}…", tests.progress),
            (true, false) => format!("{}  ·  running {}", self.test_summary(), tests.progress),
            (false, _) => format!("{}  ·  {:.2} s", self.test_summary(), tests.took.as_secs_f64()),
        };
        let action = |label: String, cx: &mut Context<Self>, act: fn(&mut Self, &mut Window, &mut Context<Self>)| {
            button(label, false).on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                act(this, window, cx);
                cx.notify();
            }))
        };
        let header = div()
            .flex()
            .gap_4()
            .items_center()
            .px_4()
            .py_1()
            .child(div().text_color(rgb(tint)).child(summary))
            .child(div().flex_1().min_w_0().overflow_hidden().whitespace_nowrap().child(format!(
                "{}   {}",
                tests.file.file_name().unwrap_or_default().to_string_lossy(),
                tests.note
            )))
            .child(if running {
                action("Stop".into(), cx, |this, _, _| this.stop_tests())
            } else {
                action("Run again".into(), cx, |this, window, cx| this.run_tests_again(window, cx))
            })
            .child(action("Hide  `".into(), cx, |this, _, _| this.tests.open = false));

        let rows = tests.results.iter().enumerate().map(|(index, result)| {
            let (mark, tint) = match result.status {
                Status::Passed => ("✓", look().theme.passed),
                Status::Failed => ("✗", look().theme.failed),
                Status::Skipped => ("–", look().theme.dim),
            };
            let place = result.place.as_ref().map(|(path, line)| {
                format!("{}:{line}", path.file_name().unwrap_or_default().to_string_lossy())
            });
            let detail = |text: String, tint: u32| div().pl(px(22.)).text_color(rgb(tint)).child(text);
            // Code lines up only in a font for code.
            let code = |text: String, tint: u32| detail(text, tint).font_family(look().font.clone()).text_size(px(12.));
            let (number, order) = (tests.number, tests.order[index]);
            let mut row = div()
                .flex()
                .flex_col()
                .px_4()
                .py(px(2.))
                .when(tests.selected == Some(index), |row| row.bg(rgb(look().theme.selected)))
                .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                    // Others can have arrived since this was drawn.
                    if let Some(index) = this.tests.find(number, order) {
                        this.show_result(index, window, cx);
                    }
                }))
                .child(
                    div()
                        .flex()
                        .gap_2()
                        .child(div().w(px(14.)).text_color(rgb(tint)).child(mark))
                        .child(div().text_color(rgb(look().theme.text)).child(result.name.clone()))
                        .child(place.unwrap_or_default())
                        .child(format!("{:.0} ms", result.millis)),
                );
            if result.status == Status::Passed && tests.selected != Some(index) {
                return row;
            }
            row = row.children(result.message.lines().take(8).map(|line| detail(clip(line), tint)));
            row = row.children(result.code.lines().map(|line| code(clip(line), look().theme.text)));
            if let Some((left, right)) = &result.sides {
                row = row.child(code(format!("left:   {}", clip(left)), look().theme.dim)).child(code(format!("right:  {}", clip(right)), look().theme.dim));
            }
            if !result.output.is_empty() {
                let lines = result.output.lines();
                let more = lines.clone().count().saturating_sub(MAX_LINES);
                row = row.child(detail("printed:".into(), look().theme.dim)).children(lines.take(MAX_LINES).map(|line| code(clip(line), look().theme.dim)));
                if more > 0 {
                    row = row.child(detail(format!("… and {more} more lines"), look().theme.dim));
                }
            }
            row
        });
        let list = div().id("tests").flex_1().min_h_0().overflow_y_scroll().track_scroll(&tests.scroll).children(rows);
        Some(div().flex().flex_col().h(px(230.)).bg(rgb(look().theme.panel)).border_t_1().border_color(rgb(look().theme.selected)).child(header).child(list))
    }

    /// The same file, even if you've since moved to another one.
    pub fn run_tests_again(&mut self, window: &mut Window, cx: &mut Context<Self>) {
        // Before preparing, because that can save the tests.
        if self.tabs.iter().any(|tab| tab.path.is_some() && tab.document.is_modified()) {
            // Nor may something that's waiting for this run once it's saved.
            self.tests.after_saving = None;
            self.message = "Save your changes first, or use the shortcut to do both".into();
            return;
        }
        if let Some(file) = self.prepared(self.tests.file.clone(), cx) {
            // Nothing of yours, only what preparing changed.
            self.save_and_run(file, window, cx);
        }
    }

    fn save_and_run(&mut self, file: PathBuf, window: &mut Window, cx: &mut Context<Self>) {
        self.tests.after_saving = Some(file);
        for index in 0..self.tabs.len() {
            // One whose file was deleted only matters here if it's the one you're running.
            let tab = &self.tabs[index];
            if tab.path.is_some() && (tab.document.is_modified() || tab.gone && index == self.active) {
                self.save(index, window, cx);
            }
        }
        self.run_if_saved(cx);
    }
}

const MAX_LINES: usize = 30;

/// Very long lines would be slow to draw and impossible to read.
fn clip(line: &str) -> String {
    if line.chars().count() > 300 { line.chars().take(300).chain(['…']).collect() } else { line.replace('\n', "⏎") }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn lines_are_found_again_after_changes() {
        let then = editor_core::Rope::from_str("a\nb\nc\nd\n");
        for (now, lines) in [
            ("a\nb\nc\nd\n", [0, 1, 2, 3]),
            ("new\nnew\na\nb\nc\nd\n", [2, 3, 4, 5]),
            ("a\nb\nnew\nc\nd\n", [0, 1, 3, 4]),
            ("a\nd\n", [0, 0, 0, 1]),
            ("a\nb\nC\nd\n", [0, 1, 2, 3]),
            ("", [0, 0, 0, 0]),
            ("new\na\nb\nc\nd\nnew\n", [1, 2, 3, 4]),
        ] {
            let now = editor_core::Rope::from_str(now);
            assert_eq!([0, 1, 2, 3].map(|line| line_now(line, &then, &now)), lines, "{now}");
        }
    }

    #[test]
    fn the_selected_result_stays_selected() {
        let mut tests = Tests::default();
        let add = |tests: &mut Tests, name: &str, status| {
            tests.add(TestResult { name: name.into(), status, millis: 0., message: String::new(), sides: None, place: None, code: String::new(), output: String::new() });
            tests.selected.map(|index| tests.results[index].name.clone())
        };
        add(&mut tests, "a", Status::Passed);
        assert_eq!(tests.find(0, 0), Some(0));
        assert_eq!(add(&mut tests, "b", Status::Failed), None);
        // Two can have the same name, such as compiler errors.
        add(&mut tests, "b", Status::Failed);
        assert_eq!([0, 1, 2, 3].map(|order| tests.find(0, order)), [Some(2), Some(0), Some(1), None]);
        assert_eq!(tests.find(1, 0), None);
        for selected in ["a", "b"] {
            tests.selected = tests.results.iter().position(|result| result.name == selected);
            for status in [Status::Failed, Status::Passed, Status::Skipped, Status::Failed] {
                assert_eq!(add(&mut tests, "c", status).as_deref(), Some(selected));
            }
        }
        let next = |tests: &mut Tests, selected| { tests.selected = selected; tests.next_failure() };
        let failures = tests.results.iter().filter(|result| result.status == Status::Failed).count();
        assert_eq!([None, Some(0), Some(failures - 1), Some(failures), Some(failures + 1)].map(|selected| next(&mut tests, selected)), [Some(0), Some(1), Some(0), Some(0), Some(0)]);
        assert_eq!(Tests::default().next_failure(), None);
    }
}
