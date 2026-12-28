//! Goto Anything: part of a file's name, `:42` for a line, `@name` for a function, or
//! `>name` for a command. The same box also lists recent folders.

use crate::{keymap::{self, Command, Run}, look::look, paint::*, workspace::*};
use editor_core::{Document, Position, Selection};
use editor_syntax::{Grammar, SyntaxTree};
use gpui::{Context, MouseButton, Window, div, prelude::*, px, rgb};
use std::{collections::HashSet, path::{Path, PathBuf}};

pub(crate) struct Goto {
    pub(crate) input: Document,
    root: Option<PathBuf>,
    /// Set if it's for choosing a folder.
    folders: Option<Vec<PathBuf>>,
    /// Every command with its title and keys.
    commands: Vec<(Command, String, String)>,
    /// Recently used ones first.
    files: Vec<PathBuf>,
    /// The functions and classes in the file, and the version that they're from.
    symbols: Option<(Version, Vec<(String, usize)>)>,
    /// The version that's being looked through for them.
    collecting: Option<Version>,
    /// The value of `Workspace::acts` when you pressed Enter before they were there.
    entered: Option<u64>,
    rows: Vec<Row>,
    selected: usize,
    /// The row that you moved to. Without one, the first is selected.
    picked: Option<Row>,
    /// Where you were, to go back to if you change your mind.
    before: Before,
    /// The other place that you're being shown.
    previewing: Option<usize>,
}

impl Goto {
    /// The selected line or function.
    fn target(&self) -> Option<usize> {
        match self.rows.get(self.selected)?.target {
            Target::Offset(at) => Some(at),
            _ => None,
        }
    }
}

/// The tab, what's selected in it, how far it's scrolled, and whether it still has to scroll to
/// the cursor.
type Before = (u64, Vec<Selection>, (f64, f64), bool);

fn place_in(tab: &Tab) -> Before {
    (tab.id, tab.document.selections().to_vec(), tab.scroll, tab.reveal)
}

/// The tab, its text and its colours.
type Version = (u64, u64, u64);

#[derive(Clone, Debug, PartialEq)]
struct Row {
    title: String,
    detail: String,
    target: Target,
}

#[derive(Clone, Debug, PartialEq)]
enum Target {
    File(PathBuf, Option<usize>),
    Offset(usize),
    Folder(PathBuf),
    Command(Command),
}

const MAX_FILES: usize = 20_000;
/// Also of the ones that aren't wanted, because looking at them takes time too.
const MAX_LOOKED_AT: usize = 200_000;
const MAX_ROWS: usize = 12;
/// Folders full of files that nobody opens by hand.
const SKIP: &[&str] = &["node_modules", "target", "build", "dist", "venv", "__pycache__"];

/// The top of the Git repository a file is in, or else the file's own folder.
fn project(file: &Path) -> Option<PathBuf> {
    let folder = file.parent()?;
    let home = std::env::var_os("HOME").map(PathBuf::from);
    let top = folder.ancestors().take_while(|folder| home.as_deref() != Some(folder)).find(|folder| folder.join(".git").exists());
    Some(top.unwrap_or(folder).to_path_buf())
}

/// The wanted files in these folders and the folders in them, in this order. Some folders are
/// skipped, but never these themselves.
pub(crate) fn list(folders: Vec<PathBuf>, wanted: impl Fn(&Path) -> bool) -> Vec<PathBuf> {
    let home = std::env::var_os("HOME").map(PathBuf::from);
    let (mut files, mut looked_at, mut seen) = (vec![], 0, HashSet::new());
    let mut waiting: Vec<_> = folders.into_iter().rev().map(|folder| (folder, 0)).collect();
    while let Some((folder, depth)) = waiting.pop() {
        if !seen.insert(folder.clone()) {
            continue;
        }
        // Everything you own would take very long, and isn't a folder of code.
        let deep = folder.parent().is_some() && home.as_ref() != Some(&folder);
        for entry in std::fs::read_dir(folder).into_iter().flatten().flatten() {
            let name = entry.file_name().to_string_lossy().into_owned();
            let Ok(kind) = entry.file_type() else { continue };
            if name.starts_with('.') {
                continue;
            }
            // Links to folders aren't followed, because they can go round in circles.
            if kind.is_dir() {
                if deep && depth < 8 && !SKIP.contains(&name.as_str()) {
                    waiting.push((entry.path(), depth + 1));
                }
            } else if files.len() < MAX_FILES && looked_at < MAX_LOOKED_AT {
                looked_at += 1;
                files.extend(Some(entry.path()).filter(|path| wanted(path)));
            } else {
                return files;
            }
        }
    }
    files.sort();
    files
}

/// The same letters in the same form. Some files store the accents in their names separately.
fn plain(text: &str) -> String {
    if text.is_ascii() { text.to_string() } else { normal(text) }
}

/// One lowercase letter for each, also for the İ, which gets a dot of its own.
fn lower(text: &str) -> String {
    let lower: String = text.chars().filter_map(|c| c.to_lowercase().next()).collect();
    // Some letters are only one with their accent in lowercase, such as ǰ.
    plain(&lower)
}

/// How well `query` fits, which is `plain` and then `lower`, or `None` if its letters aren't all
/// there in order. Higher is better.
fn score(query: &str, text: &str) -> Option<i32> {
    // Names of any normal length. Longer ones would take too long.
    let shown: String = plain(text).chars().take(1000).collect();
    let text: Vec<char> = lower(&shown).chars().collect();
    let shown: Vec<char> = shown.chars().collect();
    let name = text.iter().rposition(|c| *c == '/').map_or(0, |at| at + 1);
    let query: Vec<char> = query.chars().filter(|c| !c.is_whitespace()).collect();
    // A capital inside a word, as in twoSum. Where they are isn't known if some became one.
    let is_hump = |at: usize| shown.len() == text.len() && shown[at].is_uppercase() && shown[at - 1].is_lowercase();
    // Trying each place for the first letter finds "two sum" in "two_sum" and not spread out.
    let from = |start: usize| {
        let (mut total, mut last, mut at) = (0, None, start);
        for wanted in &query {
            while text.get(at)? != wanted {
                at += 1;
            }
            let begins = at == 0 || !text[at - 1].is_alphanumeric() || is_hump(at);
            total += 1 + if last.is_some_and(|last| last + 1 == at) { 6 } else { 0 } + if begins { 5 } else { 0 } + if at >= name { 3 } else { 0 };
            last = Some(at);
            at += 1;
        }
        Some(total)
    };
    let best = if query.is_empty() { Some(0) } else {
        // What isn't there from one place on isn't there from a later one either.
        (0..text.len()).filter(|start| text[*start] == query[0]).map_while(from).max()
    };
    // Of equally good ones, the shorter is closer to what was typed.
    best.map(|best| best * 100 - text.len() as i32)
}

/// Splits `name:42` into the name and the line.
fn split_line(query: &str) -> (&str, Option<usize>) {
    match query.rsplit_once(':') {
        Some((name, "")) => (name, None),
        Some((name, line)) if line.bytes().all(|c| c.is_ascii_digit()) => (name, line.parse().ok()),
        _ => (query, None),
    }
}

impl Workspace {
    pub(crate) fn open_goto(&mut self, start: &str, cx: &mut Context<Self>) {
        self.front = None;
        self.close_popups();
        let before = place_in(self.tab());
        let near = || self.tab().path.as_ref().or(self.recent.first()).and_then(|path| project(path));
        let root = self.folder.clone().or_else(near);
        let mut input = Document::new(start);
        input.set_selections(vec![Selection::cursor(input.len())]);
        let shortcuts = keymap::shortcuts();
        let keys = |command: Command| {
            let found = shortcuts.iter().find(|shortcut| shortcut.command == command);
            found.map_or(String::new(), |shortcut| keymap::pretty(&shortcut.keys))
        };
        let commands = Command::ALL.iter().map(|(command, _)| (*command, command.title(), keys(*command))).collect();
        self.goto = Some(Goto { input, folders: None, commands, root: root.clone(), files: self.recent.clone(), symbols: None, collecting: None, entered: None, rows: vec![], selected: 0, picked: None, before, previewing: None });
        self.update_goto();
        let Some(root) = root else { return };
        let listing = cx.background_spawn(async move { (list(vec![root.clone()], |_| true), root) });
        cx.spawn(async move |this, cx| {
            let (files, root) = listing.await;
            this.update(cx, |this, cx| {
                let recent = this.recent.clone();
                let Some(goto) = this.goto.as_mut().filter(|goto| goto.root.as_ref() == Some(&root)) else { return };
                let others = files.into_iter().filter(|file| !recent.contains(file));
                goto.files = recent.iter().cloned().chain(others).collect();
                this.refresh_goto();
                cx.notify();
            })
            .ok();
        })
        .detach();
    }

    /// The version of the functions that the box should show, and what they're found in, once it's
    /// known. `None` if it doesn't show any.
    fn wanted_symbols(&self) -> Option<Option<(Version, &'static Grammar, &SyntaxTree)>> {
        let goto = self.goto.as_ref().filter(|goto| goto.folders.is_none())?;
        let tab = self.tab();
        let colours = tab.colours.as_ref().filter(|_| tab.document.len() <= editor_syntax::MAX_BYTES)?;
        if !goto.input.slice(0..goto.input.len()).starts_with('@') {
            return None;
        }
        Some(colours.current().map(|(id, tree)| ((tab.id, tab.document.version(), id), colours.grammar, tree)))
    }

    /// Finds them in the background, because that looks at the whole file.
    pub(crate) fn update_symbols(&mut self, cx: &mut Context<Self>) {
        let Some(Some((version, grammar, tree))) = self.wanted_symbols() else { return };
        let (tree, text) = (tree.clone(), self.tab().document.snapshot());
        let goto = self.goto.as_mut().unwrap();
        if goto.collecting == Some(version) {
            return;
        }
        goto.collecting = Some(version);
        let finding = cx.background_spawn(async move { grammar.symbols(&tree, &text) });
        cx.spawn(async move |this, cx| {
            let symbols = finding.await;
            this.update(cx, |this, cx| {
                let Some(goto) = this.goto.as_mut().filter(|goto| goto.collecting == Some(version)) else { return };
                goto.symbols = Some((version, symbols));
                this.refresh_goto();
                let ready = this.symbols().is_some();
                let Some(goto) = &mut this.goto else { return };
                // The first one is shown already, so it only has to stay.
                if ready && goto.entered.take() == Some(this.acts) && !goto.rows.is_empty() {
                    this.goto = None;
                }
                cx.notify();
            })
            .ok();
        })
        .detach();
    }

    /// The functions, if they've been found.
    fn symbols(&self) -> Option<&[(String, usize)]> {
        let (version, ..) = self.wanted_symbols()??;
        let (from, symbols) = self.goto.as_ref()?.symbols.as_ref()?;
        (*from == version).then_some(symbols)
    }

    /// Whether it shows functions, but they aren't known yet.
    fn is_finding_symbols(&self) -> bool {
        self.wanted_symbols().is_some() && self.symbols().is_none()
    }

    pub(crate) fn update_goto(&mut self) {
        if let Some(goto) = &mut self.goto {
            goto.picked = None;
        }
        self.find_rows();
        self.preview_goto();
    }

    /// The same when something arrives in the background. You can have scrolled away from what
    /// you're being shown, so that only changes if it has to.
    pub(crate) fn refresh_goto(&mut self) {
        self.find_rows();
        if let Some(goto) = &mut self.goto
            && let Some(picked) = &goto.picked
        {
            // A function can be somewhere else in the file by now.
            let moved = |row: &Row| row.title == picked.title && matches!((&row.target, &picked.target), (Target::Offset(_), Target::Offset(_)));
            let same = goto.rows.iter().position(|row| row.target == picked.target && row.title == picked.title);
            goto.selected = same.or_else(|| goto.rows.iter().position(moved)).unwrap_or(0);
        }
        let other = |goto: &Goto| goto.before.0 != self.tab().id || goto.target() != goto.previewing;
        if self.goto.as_ref().is_some_and(other) {
            self.preview_goto();
        }
    }

    /// Call this when a file has opened that you're not taken to. It can be in front all the
    /// same, in place of the empty tab.
    pub(crate) fn opened_behind(&mut self) {
        if !self.nothing_open()
            && let Some((acts, line)) = self.line_wanted.take()
            && acts == self.acts
        {
            self.put_cursor(self.active, Position { line, utf16: 0 }, None);
        }
        self.refresh_goto();
    }

    fn find_rows(&mut self) {
        let Some(goto) = &self.goto else { return };
        // What it starts with is as you typed it. A file's name can begin with a wide ＠.
        let query = goto.input.slice(0..goto.input.len());
        let tab = self.tab();
        let document = &tab.document;
        let mut rows: Vec<(i32, Row)> = vec![];
        if let Some(folders) = &goto.folders {
            let home = std::env::var("HOME").unwrap_or_default();
            let query = lower(&plain(&query));
            for (i, folder) in folders.iter().enumerate() {
                let shown = folder.to_string_lossy().replacen(&home, "~", 1);
                let Some(score) = score(&query, &shown) else { continue };
                let title = folder.file_name().map_or(shown.clone(), |name| name.to_string_lossy().into_owned());
                let score = if query.trim().is_empty() { -(i as i32) } else { score };
                rows.push((score, Row { title, detail: shown, target: Target::Folder(folder.clone()) }));
            }
            rows.push((i32::MIN, Row { title: "Open another folder…".into(), detail: String::new(), target: Target::Command(Command::OpenFolder) }));
        } else if let Some(name) = query.strip_prefix('>').map(|name| lower(&plain(name))) {
            for (i, (command, title, keys)) in goto.commands.iter().enumerate() {
                let Some(score) = score(&name, title) else { continue };
                let score = if name.trim().is_empty() { -(i as i32) } else { score };
                rows.push((score, Row { title: title.clone(), detail: keys.clone(), target: Target::Command(*command) }));
            }
        } else if let Some(name) = query.strip_prefix('@').map(|name| lower(&plain(name))) {
            // All of them, in the order of the file, until something is typed.
            let score = |title: &str| if name.trim().is_empty() { Some(0) } else { score(&name, title) };
            let mut found: Vec<_> = self.symbols().unwrap_or_default().iter().filter_map(|symbol| Some((score(&symbol.0)?, symbol))).collect();
            found.sort_by_key(|(score, _)| std::cmp::Reverse(*score));
            rows.extend(found.into_iter().take(MAX_ROWS).map(|(score, (title, at))| {
                let detail = format!("line {}", document.line_of((*at).min(document.len())) + 1);
                (score, Row { title: title.clone(), detail, target: Target::Offset(*at) })
            }));
        } else if let ("", Some(line)) = split_line(&query) {
            let line = line.clamp(1, document.line_count());
            let target = Target::Offset(document.line_start(line - 1));
            rows.push((0, Row { title: format!("Line {line}"), detail: format!("of {}", document.line_count()), target }));
        } else if !query.starts_with(':') {
            let (name, line) = split_line(&query);
            let name = lower(&plain(name));
            let root = goto.root.as_deref();
            for (i, file) in goto.files.iter().enumerate() {
                // The file you're in comes last when you haven't typed anything.
                let here = tab.path.as_ref() == Some(file);
                let inside = root.and_then(|root| file.strip_prefix(root).ok());
                let shown = inside.unwrap_or(file).to_string_lossy().into_owned();
                // The long path of a recent file from elsewhere would match almost anything.
                let searched = if inside.is_some() { shown.clone() } else { file.file_name().unwrap_or_default().to_string_lossy().into_owned() };
                let Some(score) = score(&name, &searched) else { continue };
                let recent = self.recent.len().saturating_sub(i).min(20) as i32 * 10;
                let score = if name.trim().is_empty() { -(i as i32) - if here { 1 << 20 } else { 0 } } else { score + recent };
                let title = file.file_name().unwrap_or_default().to_string_lossy().into_owned();
                let folder = shown.strip_suffix(&title).unwrap_or("").trim_end_matches('/').to_string();
                rows.push((score, Row { title, detail: folder, target: Target::File(file.clone(), line) }));
            }
        }
        rows.sort_by_key(|(score, _)| std::cmp::Reverse(*score));
        rows.truncate(MAX_ROWS);
        let rows: Vec<Row> = rows.into_iter().map(|(_, row)| row).collect();
        let goto = self.goto.as_mut().unwrap();
        if goto.rows != rows {
            goto.rows = rows;
            goto.selected = 0;
        }
    }

    /// Shows the selected line or function while you're still choosing.
    fn preview_goto(&mut self) {
        let tab = &mut self.tabs[self.active];
        let Some(goto) = &mut self.goto else { return };
        // A file can open behind the box, in place of the empty tab.
        if tab.id != goto.before.0 {
            (goto.before, goto.previewing) = (place_in(tab), None);
        }
        let target = goto.target();
        let shown = std::mem::replace(&mut goto.previewing, target);
        match target {
            Some(at) => {
                tab.document.set_selections(vec![Selection::cursor(at.min(tab.document.len()))]);
                tab.reveal = true;
            }
            None if shown.is_some() => {
                let (_, selections, scroll, reveal) = goto.before.clone();
                tab.document.set_selections(selections);
                (tab.scroll, tab.reveal) = (scroll, reveal);
            }
            None => {}
        }
    }

    /// Keys while the box is open. Returns whether the key was used.
    pub(crate) fn run_in_goto(&mut self, command: Command, window: &mut Window, cx: &mut Context<Self>) -> bool {
        let finding = self.is_finding_symbols();
        let Some(goto) = &mut self.goto else { return false };
        let count = goto.rows.len();
        match command {
            Command::Up | Command::Down if count > 0 => {
                goto.selected = (goto.selected + if command == Command::Up { count - 1 } else { 1 }) % count;
                goto.picked = goto.rows.get(goto.selected).cloned();
                self.preview_goto();
            }
            Command::Newline if count == 0 && finding => goto.entered = Some(self.acts),
            Command::Newline => {
                let selected = goto.selected;
                self.accept_goto(selected, window, cx);
            }
            Command::Cancel | Command::Goto | Command::GotoFolder | Command::GotoCommand => {
                // Nothing selected means going back.
                goto.rows.clear();
                self.preview_goto();
                self.goto = None;
            }
            command => {
                if !edit_text(&mut goto.input, command, 1, true, cx) {
                    self.goto = None;
                    return false;
                }
                self.update_goto();
            }
        }
        self.marked = None;
        true
    }

    fn accept_goto(&mut self, index: usize, window: &mut Window, cx: &mut Context<Self>) {
        let Some(goto) = &mut self.goto else { return };
        goto.selected = index;
        let Some(row) = goto.rows.get(index).cloned() else { return };
        let (_, line) = split_line(&goto.input.slice(0..goto.input.len()));
        self.preview_goto();
        self.goto = None;
        match row.target {
            Target::File(path, line) => {
                let then = line.map_or(Then::Show, |line| Then::GoTo(Position { line: line.saturating_sub(1), utf16: 0 }, None));
                self.open_then(path, then, window, cx);
            }
            Target::Folder(folder) => self.work_in(folder, cx),
            Target::Command(command) => self.run(&Run(command), window, cx),
            // The file that you mean can still be on its way.
            Target::Offset(_) if self.nothing_open() => self.line_wanted = line.map(|line| (self.acts, line.saturating_sub(1))),
            Target::Offset(_) => self.find.focus = None,
        }
    }

    /// The names in the list, for tests.
    pub fn goto_rows(&self) -> Vec<String> {
        self.goto.iter().flat_map(|goto| goto.rows.iter().map(|row| row.title.clone())).collect()
    }

    pub(crate) fn used(&mut self, path: PathBuf) {
        self.recent.retain(|other| *other != path);
        self.recent.insert(0, path);
        self.recent.truncate(50);
    }

    /// Makes this the folder that's searched, and shows what's in it.
    fn work_in(&mut self, folder: PathBuf, cx: &mut Context<Self>) {
        self.folders.retain(|other| *other != folder);
        self.folders.insert(0, folder.clone());
        self.folders.truncate(20);
        self.folder = Some(folder);
        self.open_goto("", cx);
    }

    pub(crate) fn open_recent_folders(&mut self, cx: &mut Context<Self>) {
        let mut folders = self.folders.clone();
        // Folders of recent files count too, so there's something here from the start.
        for folder in self.recent.iter().filter_map(|path| project(path)) {
            if !folders.contains(&folder) {
                folders.push(folder);
            }
        }
        folders.retain(|folder| folder.is_dir());
        self.open_goto("", cx);
        if let Some(goto) = &mut self.goto {
            goto.folders = Some(folders);
        }
        self.update_goto();
    }

    pub(crate) fn choose_folder(&mut self, cx: &mut Context<Self>) {
        let options = gpui::PathPromptOptions { files: false, directories: true, multiple: false, prompt: None };
        let choice = cx.prompt_for_paths(options);
        cx.spawn(async move |this, cx| {
            if let Ok(Ok(Some(paths))) = choice.await {
                this.update(cx, |this, cx| {
                    if let Some(path) = paths.into_iter().next() {
                        this.work_in(std::fs::canonicalize(&path).unwrap_or(path), cx);
                    }
                    cx.notify();
                })
                .ok();
            }
        })
        .detach();
    }

    pub(crate) fn render_goto(&self, cx: &mut Context<Self>) -> Option<gpui::Div> {
        let goto = self.goto.as_ref()?;
        let theme = &look().theme;
        let rows = goto.rows.iter().enumerate().map(|(index, row)| {
            let clicked = row.clone();
            div()
                .flex()
                .gap_4()
                .px_2()
                .py(px(3.))
                .rounded(px(4.))
                .when(index == goto.selected, |it| it.bg(rgb(theme.selected)))
                .child(div().text_color(rgb(theme.text)).child(row.title.clone()))
                .child(div().flex_1().min_w_0().overflow_hidden().whitespace_nowrap().child(row.detail.clone()))
                .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                    cx.stop_propagation();
                    // The list can have changed since it was drawn.
                    let index = this.goto.as_ref().and_then(|goto| goto.rows.iter().position(|row| *row == clicked));
                    if let Some(index) = index {
                        this.accept_goto(index, window, cx);
                    }
                    cx.notify();
                }))
        });
        let place = goto.root.as_ref().map_or("Open a file or folder first".into(), |root| root.display().to_string());
        let hint = if goto.folders.is_some() { "Recent folders".into() } else { format!(":line   @function   >command   in {place}") };
        let list = div()
            .w(px(560.))
            .p_2()
            .rounded(px(8.))
            .bg(rgb(theme.panel))
            .border_1()
            .border_color(rgb(theme.selected))
            // Or the click would go to the text behind it and close the box.
            .on_mouse_down(MouseButton::Left, |_, _, cx| cx.stop_propagation())
            .child(render_box(&goto.input, true, &cx.entity()).overflow_hidden())
            .children(rows)
            .children(goto.rows.is_empty().then(|| div().px_2().py_1().child(if self.is_finding_symbols() { "Looking for functions…" } else { "Nothing matches" })))
            .child(div().px_2().pt_2().overflow_hidden().whitespace_nowrap().child(hint));
        Some(div().absolute().top_0().left_0().right_0().flex().justify_center().child(list))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_best_match_comes_first() {
        let best = |query: &str, files: &[&'static str]| *files.iter().max_by_key(|file| score(query, file)).unwrap();
        assert_eq!(best("two sum", &["trees/two_way_summary.py", "arrays/two_sum.py", "two/a/sum/other.py"]), "arrays/two_sum.py");
        assert_eq!(best("tree", &["trees/invert.py", "misc/tree.py"]), "misc/tree.py");
        assert_eq!(best("ts", &["tests.py", "two_sum.py"]), "two_sum.py");
        assert_eq!(best("é漢", &["e.py", "É漢.py"]), "É漢.py");
        // However the letters are stored, and in Turkish too.
        for (query, text) in [("caf\u{e9}", "cafe\u{301}.py"), ("cafe\u{301}", "Caf\u{e9}.py"), ("İ", "İ"), ("İstanbul", "İstanbul.py"), ("istanbul", "İstanbul.py"), ("j\u{30c}", "J\u{30c}.py")] {
            assert!(score(&lower(&plain(query)), text).is_some(), "{query} {text}");
        }
        assert!(score(&lower(&plain("cafe\u{301}")), "cafe.py").is_none());
        // These are one with their accent in lowercase, but not as capitals.
        for small in ["ǰ", "ẖ", "ẗ", "ẘ", "ẙ", "ΐ", "ΰ", "é"] {
            for (query, text) in [(small, small.to_uppercase()), (&small.to_uppercase(), small.into())] {
                assert!(score(&lower(&plain(query)), &format!("a{text}b.py")).is_some(), "{query} {text}");
            }
        }
        // A capital still begins a word after an accent.
        assert!(score("s", "étéSum") > score("s", "étésum"));
        let started = std::time::Instant::now();
        for text in ["a".repeat(200_000), format!("{}b", "a".repeat(200_000))] { score("ab", &text); }
        assert!(started.elapsed().as_secs() < 2);
        assert!(score("xyz", "two_sum.py").is_none() && score("", "a").is_some());
        assert_eq!(split_line("a.py:12"), ("a.py", Some(12)));
        assert_eq!(split_line("a.py:"), ("a.py", None));
        assert_eq!(split_line("a:b"), ("a:b", None));
    }
}
