//! The keyboard shortcuts screen: every command, its keys, and a way to change them.

use crate::{
    files::Stamp,
    keymap::{self, Binding, Change, Command, Shortcut},
    look::look,
    paint::*,
    settings_screen::{note_save, notice},
    synced::Shared,
    workspace::*,
};
use editor_core::Document;
use gpui::{Context, Keystroke, MouseButton, ScrollHandle, Window, div, prelude::*, px, rgb};
use std::{path::Path, time::{Duration, Instant, SystemTime}};

pub(crate) struct Shortcuts {
    pub(crate) search: Document,
    all: Vec<Shortcut>,
    selected: usize,
    recording: Option<Recording>,
    problem: String,
    scroll: ScrollHandle,
}

/// Waiting for you to press a new shortcut.
struct Recording {
    command: Command,
    old: Option<Shortcut>,
    keys: Vec<String>,
    last: Option<Instant>,
}

/// One line of the list. Commands without keys are listed too.
#[derive(Clone)]
pub(crate) struct Line {
    command: Command,
    shortcut: Option<Shortcut>,
}

impl Shortcuts {
    fn new() -> Self {
        Shortcuts {
            search: Document::new(""),
            all: keymap::shortcuts(),
            selected: 0,
            recording: None,
            problem: String::new(),
            scroll: ScrollHandle::new(),
        }
    }

    pub(crate) fn lines(&self) -> Vec<Line> {
        let search = self.search.slice(0..self.search.len()).to_lowercase();
        let lines = Command::ALL.iter().flat_map(|(command, _)| {
            let mut lines: Vec<Line> = self
                .all
                .iter()
                .filter(|shortcut| shortcut.command == *command)
                .map(|shortcut| Line { command: *command, shortcut: Some(shortcut.clone()) })
                .collect();
            if lines.is_empty() {
                lines.push(Line { command: *command, shortcut: None });
            }
            lines
        });
        lines
            .filter(|line| {
                let keys = line.shortcut.as_ref().map_or(String::new(), |it| format!("{} {}", it.keys, keymap::pretty(&it.keys)));
                let text = format!("{} {} {keys}", line.command.title(), line.command.name()).to_lowercase();
                search.split_whitespace().all(|word| text.contains(word))
            })
            .collect()
    }

    /// Other commands affected by the keys being recorded.
    fn conflicts(&self) -> Vec<String> {
        let Some(recording) = &self.recording else { return vec![] };
        let keys = recording.keys.join(" ");
        if keys.is_empty() {
            return vec![];
        }
        let when = recording.old.as_ref().and_then(|old| old.when.clone());
        self.all
            .iter()
            .filter(|other| other.command != recording.command)
            .filter_map(|other| {
                let title = other.command.title();
                if other.keys == keys {
                    let same_place = other.when == when;
                    return Some(if same_place { format!("Replaces \"{title}\"") } else { format!("Also used by \"{title}\" in some places") });
                }
                let starts = |long: &str, short: &str| long.strip_prefix(short).is_some_and(|rest| rest.starts_with(' '));
                (starts(&other.keys, &keys) || starts(&keys, &other.keys))
                    .then(|| format!("Overlaps with {} for \"{title}\"", keymap::pretty(&other.keys)))
            })
            .take(3)
            .collect()
    }
}

impl Workspace {
    pub(crate) fn open_shortcuts(&mut self) {
        self.close_popups();
        self.find.focus = None;
        if self.shortcuts.is_none() {
            self.shortcuts = Some(Shortcuts::new());
        }
        self.front = Some(Page::Shortcuts);
    }

    pub(crate) fn close_shortcuts(&mut self) {
        self.shortcuts = None;
        self.front = None;
        self.marked = None;
    }

    /// Uses these changes of yours to the shortcuts.
    pub(crate) fn apply_shortcuts(&mut self, user: Vec<Binding>, cx: &mut Context<Self>) {
        if let Some(screen) = &mut self.shortcuts {
            screen.all = keymap::shortcuts_with(user.clone());
        }
        keymap::apply(user, cx);
    }

    /// The titles and keys on the screen, for tests.
    pub fn shortcut_lines(&self) -> Vec<(String, String)> {
        let lines = self.shortcuts.iter().flat_map(Shortcuts::lines);
        lines.map(|line| (line.command.title(), line.shortcut.map_or(String::new(), |it| keymap::pretty(&it.keys)))).collect()
    }
    pub fn is_recording_shortcut(&self) -> bool {
        (self.front == Some(Page::Shortcuts)) && self.shortcuts.as_ref().is_some_and(|screen| screen.recording.is_some())
    }

    /// Keys while the shortcuts screen is in front. Returns whether the key was used.
    pub(crate) fn run_in_shortcuts(&mut self, command: Command, cx: &mut Context<Self>) -> bool {
        let Some(screen) = &mut self.shortcuts else { return false };
        let count = screen.lines().len();
        match command {
            Command::New | Command::Open | Command::Quit | Command::Keybindings | Command::KeybindingsFile => return false,
            Command::Settings | Command::SettingsFile | Command::SyncNow => return false,
            Command::NextTab | Command::PreviousTab => self.activate(self.active, cx),
            Command::CloseTab => self.close_shortcuts(),
            Command::Cancel if screen.search.is_empty() => self.close_shortcuts(),
            Command::Cancel => screen.search = Document::new(""),
            Command::Up | Command::Down if count > 0 => {
                let step = if command == Command::Up { count - 1 } else { 1 };
                screen.selected = (screen.selected.min(count - 1) + step) % count;
                screen.scroll.scroll_to_item(screen.selected);
            }
            Command::Newline => {
                let selected = screen.selected;
                self.record(selected, false);
            }
            command => {
                if edit_text(&mut screen.search, command, 1, true, cx) {
                    screen.selected = 0;
                }
                self.marked = None;
            }
        }
        true
    }

    pub(crate) fn search_shortcuts(&mut self, text: &str) {
        if let Some(screen) = &mut self.shortcuts {
            screen.search.insert(text);
            screen.selected = 0;
        }
    }

    fn record(&mut self, line: usize, add: bool) {
        let Some(screen) = &mut self.shortcuts else { return };
        let Some(line_) = screen.lines().get(line).cloned() else { return };
        screen.selected = line;
        screen.problem.clear();
        let old = line_.shortcut.filter(|_| !add);
        screen.recording = Some(Recording { command: line_.command, old, keys: vec![], last: None });
    }

    /// Takes a key press while recording, before it can do anything else.
    pub(crate) fn record_key(&mut self, key: &Keystroke, cx: &mut Context<Self>) {
        let Some(screen) = &mut self.shortcuts else { return };
        let Some(recording) = &mut screen.recording else { return };
        cx.notify();
        if !keymap::can_be_recorded(key) {
            screen.problem = "That key can't be used in a shortcut on this keyboard. Try another one.".into();
            return;
        }
        let Some(key) = keymap::pressed(key) else { return };
        screen.problem.clear();
        match key.as_str() {
            "escape" => screen.recording = None,
            "backspace" => recording.keys.clear(),
            "enter" if recording.keys.is_empty() => screen.problem = "Press the new shortcut first".into(),
            "enter" => {
                let Some(Recording { command, old, keys, .. }) = screen.recording.take() else { return };
                self.change_shortcut(Change::Set { command, old, keys: keys.join(" ") }, cx);
            }
            key => {
                // Holding a key down repeats it.
                let repeated = recording.keys.last().is_some_and(|last| last == key)
                    && recording.last.is_some_and(|last| last.elapsed() < Duration::from_millis(600));
                recording.last = Some(Instant::now());
                if repeated {
                    return;
                }
                if recording.keys.len() == 2 {
                    recording.keys.clear();
                }
                if recording.keys.is_empty() && keymap::is_plain_typing(key) {
                    screen.problem = format!("{} on its own is needed for typing. Hold ⌘, ⌃ or ⌥ too.", keymap::pretty(key));
                } else {
                    recording.keys.push(key.to_string());
                }
            }
        }
    }

    pub fn change_shortcut(&mut self, change: Change, cx: &mut Context<Self>) {
        let asked = SystemTime::now();
        let file = std::fs::canonicalize(keymap::user_file()).unwrap_or(keymap::user_file());
        let open = self.tabs.iter().position(|tab| tab.path.as_ref() == Some(&file));
        let unsaved = open.is_some_and(|index| self.tabs[index].document.is_modified() || self.tabs[index].saving.is_some());
        let refused = if unsaved {
            "Your keybindings file is open with unsaved changes. Save or close it first."
        } else if self.changing_shortcut {
            "Still saving the last change. Try again in a moment."
        } else {
            ""
        };
        if let Some(screen) = &mut self.shortcuts {
            screen.problem = refused.into();
        }
        cx.notify();
        if !refused.is_empty() {
            return;
        }
        // One at a time, because each change starts from what the last one wrote.
        self.changing_shortcut = true;
        let synced = self.is_synced();
        let saving = cx.background_spawn(async move {
            let notes = |before: &str, text: &str| if synced { note_save(&Shared::Shortcuts, asked, before, text) } else { vec![] };
            let (text, stamp, notes) = keymap::save_change(&change, notes)?;
            notes.into_iter().for_each(editor_sync::Change::made);
            Ok((text, stamp))
        });
        let version = self.config_version;
        cx.spawn(async move |this, cx| {
            let result = saving.await;
            this.update(cx, |this, cx| this.shortcut_saved(&file, result, version, cx)).ok();
            if synced {
                cx.background_spawn(async { notice() }).await;
            }
        })
        .detach();
    }

    /// `version` is that of the settings when this began.
    pub(crate) fn shortcut_saved(&mut self, file: &Path, result: Result<(String, Stamp), String>, version: u64, cx: &mut Context<Self>) {
        self.changing_shortcut = false;
        let problem = match result {
            // Something newer has been applied since, so this may be out of date.
            Ok(_) if version != self.config_version => {
                self.config_outdated = true;
                String::new()
            }
            Ok((text, stamp)) => {
                // If you started editing the file meanwhile, saving it will ask what to keep.
                let open = self.tabs.iter().position(|tab| tab.path.as_deref() == Some(file));
                if let Some(index) = open.filter(|index| !self.tabs[*index].document.is_modified()) {
                    self.show_new_contents(index, &text, stamp);
                }
                let (user, problems) = keymap::parse_user(&text);
                self.config_version += 1;
                self.apply_shortcuts(user, cx);
                problems.into_iter().next().unwrap_or_default()
            }
            Err(problem) => problem,
        };
        if let Some(screen) = &mut self.shortcuts {
            screen.problem = problem;
        }
        cx.notify();
    }

    pub(crate) fn render_shortcuts(&self, window: &Window, cx: &mut Context<Self>) -> Option<impl IntoElement + use<>> {
        let screen = self.shortcuts.as_ref().filter(|_| self.front == Some(Page::Shortcuts))?;
        let click = |label: &'static str, cx: &mut Context<Self>, act: Box<dyn Fn(&mut Self, &mut Window, &mut Context<Self>)>| {
            button(label, false).on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                cx.stop_propagation();
                act(this, window, cx);
                cx.notify();
            }))
        };
        let title = column().pt_6().child(heading("Keyboard Shortcuts"));
        let top = div()
            .flex()
            .gap_3()
            .items_center()
            .py_4()
            .child(search_box(&screen.search, "Search by command or keys", screen.recording.is_none(), &cx.entity()))
            .child(click("Edit as text", cx, Box::new(|this, window, cx| this.run(&keymap::Run(Command::KeybindingsFile), window, cx))));

        let recorder = screen.recording.as_ref().map(|recording| {
            let keys = if recording.keys.is_empty() { "Press the new shortcut…".into() } else { keymap::pretty(&recording.keys.join(" ")) };
            div()
                .flex()
                .flex_col()
                .gap_1()
                .mb_3()
                .p_3()
                .rounded(px(6.))
                .bg(rgb(look().theme.panel))
                .border_1()
                .border_color(rgb(look().theme.accent))
                .child(format!("New shortcut for \"{}\"", recording.command.title()))
                .child(div().text_size(px(18.)).text_color(rgb(look().theme.text)).child(keys))
                .children(screen.conflicts().into_iter().map(|text| div().text_color(rgb(look().theme.accent)).child(text)))
                .child("↩ saves it   Esc cancels   ⌫ starts over   Press two in a row for a shortcut like ⌘K ⌘S")
        });
        let problem = (!screen.problem.is_empty())
            .then(|| div().pb_2().text_color(rgb(look().theme.failed)).child(screen.problem.clone()));

        let cell = |width: f32| div().w(px(width)).flex_none().overflow_hidden().whitespace_nowrap();
        // The commands need the space most. The buttons then go below the one that's selected.
        let narrow = window.viewport_size().width < px(860.);
        let names = div()
            .flex()
            .gap_4()
            .px_3()
            .pb_1()
            .child(div().flex_1().child("Command"))
            .child(cell(150.).child("Shortcut"))
            .when(!narrow, |it| it.child(cell(70.).child("Set by")).child(cell(270.)));
        let lines = screen.lines();
        let selected = screen.selected.min(lines.len().saturating_sub(1));
        let empty = lines.is_empty();
        let rows = lines.into_iter().enumerate().map(|(index, line)| {
            let Line { command, shortcut } = line;
            let custom = shortcut.as_ref().is_some_and(|it| it.custom);
            let place = if shortcut.as_ref().is_some_and(|it| it.when.is_some()) { "  in the find box" } else { "" };
            let keys = shortcut.as_ref().map(|it| keymap::pretty(&it.keys));
            let remove = shortcut.clone();
            let actions = cell(270.)
                .flex()
                .gap_1()
                .child(click(if shortcut.is_some() { "Change" } else { "Set" }, cx, Box::new(move |this, _, _| this.record(index, false))))
                .when(shortcut.is_some(), |it| it.child(click("Add", cx, Box::new(move |this, _, _| this.record(index, true)))))
                .children(remove.map(|old| {
                    click("Remove", cx, Box::new(move |this, _, cx| this.change_shortcut(Change::Remove(old.clone()), cx)))
                }))
                .child(click("Reset", cx, Box::new(move |this, _, cx| this.change_shortcut(Change::Reset(command), cx))));
            let line = div()
                .flex()
                .gap_4()
                .items_center()
                .h(px(32.))
                .child(
                    div().flex_1().min_w_0().flex().gap_4().overflow_hidden().whitespace_nowrap()
                        .child(div().text_color(rgb(look().theme.text)).child(command.title()))
                        .child(format!("{}{place}", command.name())),
                )
                .child(cell(150.).children(keys.map(|keys| {
                    div().flex().child(div().px_2().rounded(px(4.)).bg(rgb(look().theme.panel)).text_color(rgb(if custom { look().theme.accent } else { look().theme.text })).child(keys))
                })));
            let row = div()
                .group("shortcut")
                .flex()
                .flex_col()
                .flex_none()
                .px_3()
                .rounded(px(6.))
                .when(index == selected, |row| row.bg(rgb(look().theme.selected)))
                .on_mouse_down(MouseButton::Left, cx.listener(move |this, event: &gpui::MouseDownEvent, _, cx| {
                    if let Some(screen) = &mut this.shortcuts {
                        screen.selected = index;
                    }
                    if event.click_count == 2 {
                        this.record(index, false);
                    }
                    cx.notify();
                }));
            if narrow {
                row.child(line).when(index == selected, |row| row.child(actions.pb_2()))
            } else {
                let actions = actions.when(index != selected, |it| it.invisible().group_hover("shortcut", |it| it.visible()));
                row.child(line.child(cell(70.).child(if custom { "You" } else if shortcut.is_some() { "Default" } else { "" })).child(actions))
            }
        });
        let rows: Vec<_> = rows.collect();
        let list = div().id("shortcuts").flex_1().min_h_0().overflow_y_scroll().track_scroll(&screen.scroll).children(rows.into_iter().map(|row| column().child(row)));
        Some(
            page()
                .child(title)
                .child(column().child(top).children(recorder).children(problem).child(names))
                .child(list)
                .when(empty, |it| it.child(column().flex_1().px_3().py_4().child("No commands match"))),
        )
    }
}
