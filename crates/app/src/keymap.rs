//! Commands and the keys that run them.
//!
//! Every action has a stable name, so keybindings stay valid between versions and machines.

use crate::jsonc::{blank_comments, strip_comments, structure};
use crate::synced::Sorted;
use gpui::{Action, App, KeyBinding, KeyBindingContextPredicate, Menu, MenuItem, NoAction};
use serde_json::Value;
use std::{collections::BTreeMap, path::PathBuf, rc::Rc};

macro_rules! commands {
    ($($variant:ident $name:literal),* $(,)?) => {
        #[derive(Clone, Copy, Debug, PartialEq, Eq)]
        pub enum Command { $($variant),* }
        impl Command {
            pub const ALL: &[(Command, &str)] = &[$((Command::$variant, $name)),*];
            pub fn named(name: &str) -> Option<Command> {
                Self::ALL.iter().find(|(_, n)| *n == name).map(|(command, _)| *command)
            }
            pub fn name(self) -> &'static str {
                match self { $(Command::$variant => $name),* }
            }
            /// `edit.select_all` becomes "Edit: Select all".
            pub fn title(self) -> String {
                let capital = |text: &str| text[..1].to_uppercase() + &text[1..].replace('_', " ");
                let (group, name) = self.name().split_once('.').unwrap();
                format!("{}: {}", capital(group), capital(name))
            }
        }
    };
}

commands! {
    New "file.new", Open "file.open", OpenFolder "file.open_folder",
    Goto "goto.anything", GotoSymbol "goto.symbol", GotoLine "goto.line",
    Problems "problems.open",
    GotoCommand "goto.command", GotoFolder "goto.recent_folder",
    MoveLineUp "edit.move_line_up", MoveLineDown "edit.move_line_down",
    ZoomIn "view.zoom_in", ZoomOut "view.zoom_out", ZoomReset "view.zoom_reset",
    Save "file.save", SaveAs "file.save_as",
    CloseTab "tab.close", NextTab "tab.next", PreviousTab "tab.previous", Quit "app.quit",
    Settings "app.settings", SettingsFile "app.settings_file", SyncNow "app.sync_now",
    Keybindings "app.keybindings", KeybindingsFile "app.keybindings_file",
    Undo "edit.undo", Redo "edit.redo", Cut "edit.cut", Copy "edit.copy", Paste "edit.paste",
    Newline "edit.newline", Indent "edit.indent", Outdent "edit.outdent",
    DeleteLeft "delete.left", DeleteRight "delete.right",
    DeleteWordLeft "delete.word_left", DeleteWordRight "delete.word_right",
    DeleteLineStart "delete.line_start",
    Left "move.left", Right "move.right", Up "move.up", Down "move.down",
    WordLeft "move.word_left", WordRight "move.word_right",
    LineStart "move.line_start", LineEnd "move.line_end",
    DocumentStart "move.document_start", DocumentEnd "move.document_end",
    PageUp "move.page_up", PageDown "move.page_down",
    SelectLeft "select.left", SelectRight "select.right", SelectUp "select.up", SelectDown "select.down",
    SelectWordLeft "select.word_left", SelectWordRight "select.word_right",
    SelectLineStart "select.line_start", SelectLineEnd "select.line_end",
    SelectDocumentStart "select.document_start", SelectDocumentEnd "select.document_end",
    SelectAll "select.all", SelectNext "select.next_occurrence",
    CursorAbove "cursor.add_above", CursorBelow "cursor.add_below", Cancel "cursor.single",
    Complete "code.complete", Hover "code.hover", Definition "code.definition",
    Rename "code.rename", Format "code.format", NextProblem "code.next_problem",
    RestartServer "code.restart_server",
    Find "find.open", FindReplace "find.open_replace", FindSelection "find.use_selection",
    FindNext "find.next", FindPrevious "find.previous", FindAll "find.select_all",
    ReplaceOne "find.replace_one", ReplaceAll "find.replace_all",
    ToggleCase "find.toggle_case", ToggleWord "find.toggle_word", ToggleRegex "find.toggle_regex",
    RunTests "test.run", StopTests "test.stop", NextFailure "test.next_failure", ToggleTests "test.toggle_panel",
}

impl Command {
    /// Whether it does the same on every screen, such as Settings, because it isn't about text.
    pub(crate) fn works_everywhere(self) -> bool {
        use Command::*;
        matches!(self, New | Open | OpenFolder | Quit | Settings | SettingsFile | Keybindings | KeybindingsFile | SyncNow
            | Goto | GotoCommand | GotoFolder | Problems | ZoomIn | ZoomOut | ZoomReset)
    }
}

/// Where a shortcut applies, if not everywhere.
const PLACES: &[&str] = &["find"];

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Binding {
    keys: String,
    /// `None` turns the shortcut off.
    command: Option<Command>,
    when: Option<String>,
}

/// Runs a command. Keys, menus and later plugins all use this, so they agree.
#[derive(Clone, PartialEq, Debug, Action)]
#[action(namespace = editor, no_json)]
pub struct Run(pub Command);

/// Runs `Command::Quit`. It's apart from the others because it has to work without a window in
/// front. They must not: in the system's save dialog, ⌘V would go to the file behind it.
#[derive(Clone, PartialEq, Debug, Action)]
#[action(namespace = editor, no_json)]
pub struct QuitEditor;

pub const DEFAULTS: &str = include_str!("default_keybindings.json");

const TEMPLATE: &str = r#"// Your keybindings. They're added to the defaults and win over them.
// Changes apply as soon as you save this file.
//
//   { "keys": "cmd-shift-l", "command": "cursor.add_below" }   one shortcut
//   { "keys": "cmd-k cmd-f", "command": "code.format" }        two in a row
//   { "keys": "cmd-d", "command": null }                       turn one off
//
// Add "when": "find" for a shortcut that only counts while typing in the find box.
// Modifiers: cmd, ctrl, alt, shift. Sublime's "super+shift+d" style works too.
// If one with shift does nothing on your keyboard, record it under Keyboard Shortcuts instead.
[
]
"#;

/// Where your settings live: `$EDITOR_CONFIG_DIR`, or `~/.config/preon`.
pub fn user_file() -> PathBuf {
    folder().join("keybindings.json")
}

/// Everything in here is yours to edit, and most of it can be synced.
pub fn folder() -> PathBuf {
    std::env::var_os("EDITOR_CONFIG_DIR").map(PathBuf::from).unwrap_or_else(|| {
        PathBuf::from(std::env::var_os("HOME").unwrap_or_default()).join(".config").join(crate::NAME)
    })
}

/// Shortcuts are synced between computers with the same kind of keyboard.
#[cfg(target_os = "macos")]
const KEYBOARD: &str = "keys/mac/";
#[cfg(not(target_os = "macos"))]
const KEYBOARD: &str = "keys/pc/";

/// The name for syncing of these keys in this place.
fn synced_name(keys: &str, when: Option<&str>) -> String {
    format!("{KEYBOARD}{}/{keys}", when.unwrap_or_default())
}

/// Your changes to the shortcuts, each under its own name for syncing.
pub fn synced_values(text: &str) -> Result<BTreeMap<String, Value>, String> {
    let (_, problems) = parse_user(text);
    problems.into_iter().next().map_or_else(|| Ok(sort_synced(text).values), Err)
}

/// The entries of a text that may have mistakes in it.
pub(crate) fn sort_synced(text: &str) -> Sorted {
    let (bindings, mistakes) = if text.trim().is_empty() { (vec![], vec![]) } else { parse_entries(text) };
    let mut sorted = Sorted::default();
    for binding in bindings {
        let command = binding.command.map_or(Value::Bool(false), |command| command.name().into());
        sorted.values.insert(synced_name(&binding.keys, binding.when.as_deref()), command);
    }
    for mistake in mistakes {
        match mistake.about {
            Some((keys, when)) => drop(sorted.wrong.insert(synced_name(&keys, when.as_deref()))),
            None => sorted.unclear.push(mistake.problem),
        }
    }
    sorted
}

/// Puts a synced value into the file. `None` if this version doesn't understand it.
pub fn with_synced_value(text: &str, name: &str, value: &Value) -> Option<String> {
    let (when, keys) = name.strip_prefix(KEYBOARD)?.split_once('/')?;
    let when = (!when.is_empty()).then(|| when.to_string());
    if canonical(keys)? != keys || when.as_deref().is_some_and(|when| !PLACES.contains(&when)) {
        return None;
    }
    let command = match value {
        Value::Null | Value::Bool(false) => None,
        Value::String(name) => Some(Command::named(name)?),
        _ => return None,
    };
    let text = if text.trim().is_empty() { new_file() } else { text.to_string() };
    let text = remove(&text, |entry| entry.keys == keys && entry.when == when);
    Some(if value.is_null() { text } else { add(&text, &Binding { keys: keys.into(), command, when }) })
}

pub fn create_user_file() -> std::io::Result<PathBuf> {
    let path = user_file();
    if !path.exists() {
        std::fs::create_dir_all(path.parent().unwrap())?;
        std::fs::write(&path, new_file())?;
    }
    Ok(path)
}

fn new_file() -> String {
    format!("{TEMPLATE}\n// All commands:\n{}", command_list())
}

fn command_list() -> String {
    Command::ALL.iter().map(|(_, name)| format!("//   {name}\n")).collect()
}

/// Reads a keybindings file. Good entries are used even if others are wrong.
pub fn parse(text: &str) -> (Vec<Binding>, Vec<String>) {
    let (bindings, mistakes) = parse_entries(text);
    (bindings, mistakes.into_iter().map(|mistake| mistake.problem).collect())
}

struct Mistake {
    /// The keys and the place of the entry, if it got that far.
    about: Option<(String, Option<String>)>,
    problem: String,
}

fn parse_entries(text: &str) -> (Vec<Binding>, Vec<Mistake>) {
    let general = |problem: String| Mistake { about: None, problem };
    let value: Value = match serde_json::from_str(&strip_comments(text)) {
        Ok(value) => value,
        Err(error) => return (vec![], vec![general(format!("line {}: {error}", error.line()))]),
    };
    let Some(entries) = value.as_array() else {
        return (vec![], vec![general("the file must contain a list: [ ... ]".into())]);
    };
    let (mut bindings, mut problems) = (vec![], vec![]);
    for entry in entries {
        let Some(keys) = entry["keys"].as_str() else {
            problems.push(general(format!("missing \"keys\" in {entry}")));
            continue;
        };
        let Some(keys) = canonical(keys) else {
            problems.push(general(format!("can't understand the keys {}", entry["keys"])));
            continue;
        };
        let when = entry["when"].as_str().map(str::to_string);
        if entry.get("when").is_some() && !when.as_deref().is_some_and(|when| PLACES.contains(&when)) {
            problems.push(general(format!("\"when\" can only be \"find\", not {}", entry["when"])));
            continue;
        }
        match entry.get("command") {
            Some(Value::Null) => bindings.push(Binding { keys, command: None, when }),
            Some(Value::String(name)) => match Command::named(name) {
                Some(command) => bindings.push(Binding { keys, command: Some(command), when }),
                None => problems.push(Mistake { about: Some((keys, when)), problem: format!("there's no command called \"{name}\"") }),
            },
            _ => problems.push(Mistake { problem: format!("missing \"command\" for {keys}"), about: Some((keys, when)) }),
        }
    }
    (bindings, problems)
}

/// The capital of a letter outside A to Z, such as Ö.
fn capital(key: &str) -> Option<String> {
    let upper = key.to_uppercase();
    (!key.is_ascii() && key.chars().count() == 1 && upper.chars().count() == 1 && upper != key).then_some(upper)
}

/// The one way to write a shortcut, so that two spellings of it can be compared.
fn canonical(keys: &str) -> Option<String> {
    const MAC: gpui::OperatingSystem = gpui::OperatingSystem::Mac;
    // Keyboards report shift with a symbol as the other symbol on that key. Which one that is
    // depends on the layout. These are for the US one. Recording a shortcut works with any.
    const SHIFTED: &str = "`~1!2@3#4$5%6^7&8*9(0)-_=+[{]}\\|;:'\",<.>/?";
    let one = |key: &str| {
        let mut key = gpui::Keystroke::parse_with_os(key, MAC).ok()?;
        let symbols: Vec<char> = SHIFTED.chars().collect();
        let other = symbols.chunks(2).find(|pair| key.key.chars().eq([pair[0]]));
        if let Some(pair) = other.filter(|_| key.modifiers.shift) {
            key.key = pair[1].to_string();
            key.modifiers.shift = false;
        }
        // And with a letter outside A to Z as its capital.
        if let Some(capital) = capital(&key.key.to_lowercase()).filter(|_| key.modifiers.shift) {
            key.key = capital;
            key.modifiers.shift = false;
        }
        Some(key.unparse(MAC))
    };
    let keys: Vec<String> = normalize(keys).split(' ').map(one).collect::<Option<_>>()?;
    Some(keys.join(" "))
}

/// A pressed key, written the same way. `None` for a modifier on its own.
pub fn pressed(key: &gpui::Keystroke) -> Option<String> {
    if ["", "shift", "control", "ctrl", "alt", "platform", "cmd", "function", "fn", "capslock"].contains(&key.key.as_str()) {
        return None;
    }
    canonical(&key.unparse(gpui::OperatingSystem::Mac))
}

/// On a Turkish keyboard, shift with ı arrives as an I without shift. There's no way to write that
/// down, because in a shortcut a capital from A to Z means that shift is held.
pub fn can_be_recorded(key: &gpui::Keystroke) -> bool {
    key.modifiers.shift || !matches!(key.key.as_bytes(), [b'A'..=b'Z'])
}

/// Whether typing would become impossible with this as a shortcut.
pub fn is_plain_typing(key: &str) -> bool {
    let special = key.chars().count() > 1 && key != "space" && key != "shift-space";
    let with_shift = key.strip_prefix("shift-").is_some_and(|key| key.chars().count() == 1);
    !special || with_shift || ["enter", "tab", "backspace", "escape", "left", "right", "up", "down"].contains(&key)
}

/// `cmd-shift-d` as it's printed on a Mac keyboard: ⇧⌘D.
pub fn pretty(keys: &str) -> String {
    let one = |key: &str| {
        let Ok(key) = gpui::Keystroke::parse_with_os(key, gpui::OperatingSystem::Mac) else { return key.to_string() };
        let held = &key.modifiers;
        let shift = held.shift || capital(&key.key.to_lowercase()).is_some_and(|capital| capital == key.key);
        let symbols = [(held.function, "fn "), (held.control, "⌃"), (held.alt, "⌥"), (shift, "⇧"), (held.platform, "⌘")];
        let upper = key.key.to_uppercase();
        let name = match key.key.as_str() {
            "enter" => "↩", "tab" => "⇥", "backspace" => "⌫", "delete" => "⌦", "escape" => "Esc", "space" => "Space",
            "left" => "←", "right" => "→", "up" => "↑", "down" => "↓",
            "home" => "Home", "end" => "End", "pageup" => "Page Up", "pagedown" => "Page Down",
            _ => &upper,
        };
        symbols.iter().filter(|(held, _)| *held).map(|(_, symbol)| *symbol).collect::<String>() + name
    };
    keys.split(' ').map(one).collect::<Vec<_>>().join(" ")
}

/// Accepts Sublime's `super+shift+d` as well as `cmd-shift-d`.
fn normalize(keys: &str) -> String {
    // A capital outside A to Z means that shift is held.
    let lowercase = str::to_ascii_lowercase;
    let one = |key: &str| {
        if !key.contains('+') || key.ends_with("-+") || key == "+" {
            return lowercase(key);
        }
        let key = lowercase(key);
        // The key itself can be a plus.
        let (held, plus) = key.strip_suffix("++").map_or((&*key, ""), |held| (held, "-+"));
        let parts: Vec<&str> = held.split('+').collect();
        parts.iter().map(|part| match *part { "super" | "command" => "cmd", "option" => "alt", "control" => "ctrl", part => part })
            .collect::<Vec<_>>().join("-") + plus
    };
    keys.split_whitespace().map(one).collect::<Vec<_>>().join(" ")
}

/// The menu bar. It shows the current shortcuts, so it's set again whenever they change.
fn set_menus(cx: &App) {
    use Command::*;
    let item = |name: &'static str, command: Command| MenuItem::action(name, Run(command));
    let line = MenuItem::separator;
    cx.set_menus([
        Menu::new("Preon").items([
            item("Settings…", Settings),
            item("Keyboard Shortcuts…", Keybindings),
            item("Sync Now", SyncNow),
            line(),
            MenuItem::action("Quit", QuitEditor),
        ]),
        Menu::new("File").items([
            item("New", New),
            item("Open…", Open),
            item("Open Folder…", OpenFolder),
            item("Recent Folders…", GotoFolder),
            item("Goto Anything…", Goto),
            line(),
            item("Save", Save),
            item("Save As…", SaveAs),
            line(),
            item("Close Tab", CloseTab),
        ]),
        Menu::new("Edit").items([
            item("Undo", Undo),
            item("Redo", Redo),
            line(),
            item("Cut", Cut),
            item("Copy", Copy),
            item("Paste", Paste),
            item("Select All", SelectAll),
            line(),
            item("Find", Find),
            item("Find and Replace", FindReplace),
            item("Find Next", FindNext),
            item("Find Previous", FindPrevious),
        ]),
        Menu::new("View").items([
            item("Command Palette…", GotoCommand),
            line(),
            item("Zoom In", ZoomIn),
            item("Zoom Out", ZoomOut),
            item("Actual Size", ZoomReset),
            line(),
            item("Show or Hide Test Results", ToggleTests),
        ]),
        Menu::new("Code").items([
            item("Go to Line…", GotoLine),
            item("Go to Symbol…", GotoSymbol),
            item("Move Line Up", MoveLineUp),
            item("Move Line Down", MoveLineDown),
            line(),
            item("Go to Definition", Definition),
            item("Show Info", Hover),
            item("Rename", Rename),
            item("Format", Format),
            item("Next Problem", NextProblem),
        ]),
        Menu::new("Tests").items([
            item("Problems", Problems),
            line(),
            item("Run Tests", RunTests),
            item("Stop", StopTests),
            item("Next Failure", NextFailure),
        ]),
    ]);
}

/// A shortcut that works right now.
#[derive(Clone, Debug, PartialEq)]
pub struct Shortcut {
    pub command: Command,
    pub keys: String,
    pub when: Option<String>,
    /// Whether it's yours, rather than a default.
    pub custom: bool,
}

/// The defaults with your changes applied, in order of increasing priority.
fn merge(user: Vec<Binding>) -> Vec<(Binding, bool)> {
    let mut all: Vec<(Binding, bool)> = parse(DEFAULTS)
        .0
        .into_iter()
        .filter(|default| !user.iter().any(|mine| mine.keys == default.keys && mine.when == default.when))
        .map(|binding| (binding, false))
        .collect();
    for binding in user {
        // Of two for the same keys, the later one counts.
        all.retain(|(other, _)| other.keys != binding.keys || other.when != binding.when);
        all.push((binding, true));
    }
    all
}

fn read_user_file() -> std::io::Result<String> {
    match crate::files::read_config(&user_file()) {
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => Ok(String::new()),
        result => result,
    }
}

pub(crate) fn parse_user(text: &str) -> (Vec<Binding>, Vec<String>) {
    if text.trim().is_empty() { (vec![], vec![]) } else { parse(text) }
}

pub fn shortcuts() -> Vec<Shortcut> {
    shortcuts_in(&read_user_file().unwrap_or_default())
}

pub(crate) fn shortcuts_in(text: &str) -> Vec<Shortcut> {
    shortcuts_with(parse_user(text).0)
}

/// The shortcuts that work with these changes of yours.
pub fn shortcuts_with(user: Vec<Binding>) -> Vec<Shortcut> {
    let found = merge(user).into_iter();
    found.filter_map(|(Binding { keys, command, when }, custom)| Some(Shortcut { command: command?, keys, when, custom })).collect()
}

/// What to change from the shortcuts screen.
#[derive(Clone, Debug)]
pub enum Change {
    /// Replace a shortcut, or add one if there's no old one.
    Set { command: Command, old: Option<Shortcut>, keys: String },
    Remove(Shortcut),
    /// Back to the defaults for this command.
    Reset(Command),
}

/// Applies a change to the text of a keybindings file, keeping your comments and layout.
pub fn rewrite(text: &str, change: &Change) -> Result<String, String> {
    let mut text = if text.trim().is_empty() { new_file() } else { text.to_string() };
    let (_, before) = parse(&text);
    if !is_list(&text) {
        return Err(format!("Your keybindings file has a mistake, so it can't be changed here: {}", before.join(", ")));
    }
    let off = |shortcut: &Shortcut| Binding { keys: shortcut.keys.clone(), command: None, when: shortcut.when.clone() };
    match change {
        Change::Set { command, old, keys } => {
            let when = old.as_ref().and_then(|old| old.when.clone());
            if let Some(old) = old {
                text = remove(&text, |entry| entry.command == Some(old.command) && entry.keys == old.keys && entry.when == old.when);
                if !old.custom && old.keys != *keys {
                    text = add(&text, &off(old));
                }
            }
            // Whatever you had on these keys makes way, including having turned them off.
            text = remove(&text, |entry| entry.keys == *keys && entry.when == when);
            let wanted = Shortcut { command: *command, keys: keys.clone(), when: when.clone(), custom: false };
            if !shortcuts_in(&text).contains(&wanted) {
                text = add(&text, &Binding { keys: keys.clone(), command: Some(*command), when });
            }
        }
        Change::Remove(old) => {
            text = remove(&text, |entry| entry.keys == old.keys && entry.when == old.when);
            // Also when removing yours uncovers a default on the same keys.
            if shortcuts_in(&text).iter().any(|shortcut| shortcut.keys == old.keys && shortcut.when == old.when) {
                text = add(&text, &off(old));
            }
        }
        Change::Reset(command) => {
            let defaults: Vec<Shortcut> = shortcuts_in("[]").into_iter().filter(|shortcut| shortcut.command == *command).collect();
            text = remove(&text, |entry| {
                entry.command == Some(*command)
                    || defaults.iter().any(|default| default.keys == entry.keys && default.when == entry.when)
            });
        }
    }
    if !is_list(&text) {
        return Err("That didn't work, so your keybindings file wasn't changed".into());
    }
    let (_, after) = parse(&text);
    if after.len() > before.len() { Err(format!("That didn't work: {}", after.join(", "))) } else { Ok(text) }
}

fn is_list(text: &str) -> bool {
    serde_json::from_str::<Value>(&strip_comments(text)).is_ok_and(|value| value.is_array())
}

/// Where each entry of the list is.
fn entries(text: &str) -> Vec<(std::ops::Range<usize>, Option<Binding>)> {
    let (mut depth, mut start, mut found) = (0, 0, vec![]);
    for (at, c) in structure(&blank_comments(text)) {
        match c {
            b'{' | b'[' => {
                depth += 1;
                if depth == 2 {
                    start = at;
                }
            }
            b'}' | b']' => {
                depth -= 1;
                if depth == 1 {
                    let binding = parse(&format!("[{}]", &text[start..=at])).0.pop();
                    found.push((start..at + 1, binding));
                }
            }
            _ => {}
        }
    }
    found
}

fn remove(text: &str, unwanted: impl Fn(&Binding) -> bool) -> String {
    let mut text = text.to_string();
    for (range, binding) in entries(&text).into_iter().rev() {
        if !binding.as_ref().is_some_and(&unwanted) {
            continue;
        }
        let items = structure(&blank_comments(&text));
        let (mut start, mut end) = (range.start, range.end);
        let next = items.iter().find(|(at, _)| *at >= range.end);
        let previous = items.iter().rev().find(|(at, _)| *at < range.start);
        if let Some((at, b',')) = next {
            // Keep a comment between the entry and its comma, by removing the comma by itself.
            if text[end..*at].trim().is_empty() { end = at + 1 } else { text.replace_range(*at..at + 1, " ") }
        } else if let Some((at, b',')) = previous {
            text.replace_range(*at..at + 1, " ");
        }
        // If nothing else is on the line, the whole line goes.
        let line_start = text[..start].rfind('\n').map_or(0, |at| at + 1);
        let line_end = text[end..].find('\n').map_or(text.len(), |at| end + at + 1);
        if text[line_start..start].trim().is_empty() && text[end..line_end].trim().is_empty() {
            (start, end) = (line_start, line_end);
        }
        text.replace_range(start..end, "");
    }
    text
}

fn add(text: &str, binding: &Binding) -> String {
    let mut text = text.to_string();
    let quoted = |text: &str| Value::from(text).to_string();
    let command = binding.command.map_or("null".into(), |command| quoted(command.name()));
    let when = binding.when.as_ref().map_or(String::new(), |when| format!(", \"when\": {}", quoted(when)));
    let entry = format!("  {{ \"keys\": {}, \"command\": {command}{when} }}\n", quoted(&binding.keys));
    let items = structure(&blank_comments(&text));
    let close = items.iter().rposition(|(_, c)| *c == b']').expect("checked to be a list");
    let close_at = items[close].0;
    // Whatever is last now needs a comma after it, even if it isn't an entry.
    let blanked = blank_comments(&text);
    let last = blanked[..close_at].trim_end();
    let empty = serde_json::from_str::<Vec<Value>>(&strip_comments(&text)).is_ok_and(|list| list.is_empty());
    let comma = (!empty && !last.ends_with(',')).then_some(last.len());
    let line_start = text[..close_at].rfind('\n').map_or(0, |at| at + 1);
    if text[line_start..close_at].trim().is_empty() {
        text.insert_str(line_start, &entry);
    } else {
        text.insert_str(close_at, &format!("\n{entry}"));
    }
    if let Some(at) = comma {
        text.insert(at, ',');
    }
    text
}

/// Changes your keybindings file. The caller still has to `load` it. Returns what's in it now, and
/// what `about_to` made of its old and new text just before.
pub fn save_change<T>(change: &Change, about_to: impl FnOnce(&str, &str) -> T) -> Result<(String, crate::files::Stamp, T), String> {
    let path = user_file();
    let explain = |error: std::io::Error| format!("Couldn't change your keybindings: {error}");
    let expected = crate::files::stamp(&path);
    let before = read_user_file().map_err(explain)?;
    let text = rewrite(&before, change)?;
    std::fs::create_dir_all(path.parent().unwrap()).map_err(explain)?;
    let made = about_to(&before, &text);
    let stamp = crate::files::write(&path, expected, std::iter::once(text.as_str())).map_err(explain)?;
    Ok((text, stamp, made))
}

/// Replaces all keybindings with the defaults plus yours. Returns any problems found.
pub fn load(cx: &mut App) -> Vec<String> {
    let (user, problems) = read();
    apply(user, cx);
    problems
}

/// Your changes to the shortcuts, and any problems with them. Can take a while.
pub fn read() -> (Vec<Binding>, Vec<String>) {
    match read_user_file() {
        Ok(text) => parse_user(&text),
        Err(error) => (vec![], vec![error.to_string()]),
    }
}

/// Replaces all keybindings with the defaults plus these.
pub fn apply(user: Vec<Binding>, cx: &mut App) {
    let mut bindings: Vec<Binding> = merge(user).into_iter().map(|(binding, _)| binding).collect();
    cx.clear_key_bindings();
    // For the same keys, the last one that applies wins, so the special places go last.
    bindings.sort_by_key(|binding| binding.when.is_some());
    let bindings: Vec<KeyBinding> = bindings
        .into_iter()
        .filter_map(|Binding { keys, command, when }| {
            let when = when.and_then(|when| KeyBindingContextPredicate::parse(&when).ok()).map(Rc::new);
            // Turning a shortcut off must also hide one that applies everywhere.
            let action: Box<dyn Action> = match command {
                Some(Command::Quit) => Box::new(QuitEditor),
                Some(command) => Box::new(Run(command)),
                None => Box::new(NoAction {}),
            };
            KeyBinding::load(&keys, action, when, false, None, cx).ok()
        })
        .collect();
    cx.bind_keys(bindings);
    set_menus(cx);
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn defaults_are_valid_and_unique() {
        let (bindings, problems) = parse(DEFAULTS);
        assert!(problems.is_empty(), "{problems:?}");
        let mut keys: Vec<_> = bindings.iter().map(|binding| (&binding.keys, &binding.when)).collect();
        let count = keys.len();
        keys.sort();
        keys.dedup();
        assert_eq!(keys.len(), count, "the same keys are used twice");
        assert!(parse(TEMPLATE).1.is_empty());
    }

    #[test]
    fn reads_comments_sublime_style_and_reports_mistakes() {
        let text = r#"[ // comment with "quotes"
            { "keys": "super+shift+D", "command": "edit.undo" }, /* two
            lines */ { "keys": "cmd-k cmd-/", "command": null },
            { "keys": "cmd-e", "command": "no.such" }, { "command": "edit.undo" },
        ]"#;
        let (bindings, problems) = parse(text);
        let binding = |keys: &str, command| Binding { keys: keys.into(), command, when: None };
        assert_eq!(bindings, [binding("cmd-shift-d", Some(Command::Undo)), binding("cmd-k cmd-/", None)]);
        assert_eq!(parse(r#"[{ "keys": "a", "command": null, "when": "moon" }]"#).1.len(), 1);
        assert_eq!(problems.len(), 2, "{problems:?}");
        assert!(parse("[\n\n{ nope }]").1[0].starts_with("line 3"));
        assert_eq!(strip_comments(r#"["a//b", "/*", "\"//"]"#), r#"["a//b", "/*", "\"//"]"#);
    }

    fn shortcut(command: Command, keys: &str, custom: bool) -> Shortcut {
        Shortcut { command, keys: keys.into(), when: None, custom }
    }
    fn keys_for(text: &str, command: Command) -> Vec<String> {
        shortcuts_in(text).into_iter().filter(|s| s.command == command).map(|s| s.keys).collect()
    }

    #[test]
    fn different_spellings_are_the_same_shortcut() {
        assert_eq!(canonical("shift-cmd-d"), canonical("super+shift+D"));
        assert_eq!(canonical("cmd-shift-]"), Some("cmd-}".into()), "as a real keyboard reports it");
        assert_eq!(canonical("cmd--"), Some("cmd--".into()));
        for (keys, wanted) in [("super++", "cmd-+"), ("ctrl++", "ctrl-+"), ("super+alt++", "alt-cmd-+"), ("super+k super++", "cmd-k cmd-+"), ("super+-", "cmd--"), ("cmd-+", "cmd-+"), ("+", "+")] {
            assert_eq!(canonical(keys).as_deref(), Some(wanted), "{keys}");
        }
        assert_eq!(canonical("cmd-nonsense-x"), None);
        assert_eq!(pretty("ctrl-alt-cmd-shift-up"), "⌃⌥⇧⌘↑");
        assert_eq!(pretty("cmd-k cmd-i"), "⌘K ⌘I");
        for key in ["a", "shift-a", "A", "space", "enter", "?"] { assert!(is_plain_typing(key), "{key}"); }
        for key in ["cmd-a", "f5", "alt-enter", "ctrl-space", "shift-tab"] { assert!(!is_plain_typing(key), "{key}"); }
        // Outside A to Z, keyboards report the capital instead of shift.
        let press = |key: &str, shift| pressed(&gpui::Keystroke { modifiers: gpui::Modifiers { platform: true, shift, ..Default::default() }, key: key.into(), key_char: None }).unwrap();
        assert_eq!((press("ö", false), press("Ö", false), press("s", true)), ("cmd-ö".into(), "cmd-Ö".into(), "cmd-shift-s".into()));
        assert_eq!((canonical("cmd-shift-ö"), canonical("super+shift+ö"), canonical("cmd-Ö")), (Some("cmd-Ö".into()), Some("cmd-Ö".into()), Some("cmd-Ö".into())));
        assert_eq!((canonical("cmd-shift-Ö"), canonical("cmd-shift-ß")), (Some("cmd-Ö".into()), Some("cmd-shift-ß".into())));
        assert_eq!((pretty("cmd-Ö"), pretty("cmd-ö"), pretty("cmd-ß")), ("⇧⌘Ö".into(), "⌘Ö".into(), "⌘SS".into()));
        for (command, name) in Command::ALL { assert_eq!(command.name(), *name); }
        assert_eq!(Command::SelectAll.title(), "Select: All");
    }

    #[test]
    fn changing_the_file_keeps_comments() {
        let text = "// mine\n[\n  // undo, my way\n  { \"keys\": \"cmd-u\", \"command\": \"edit.undo\" }, // é\n  { \"keys\": \"cmd-9\", \"command\": \"select.all\" } // last\n]\n// end\n";
        let mine = shortcut(Command::SelectAll, "cmd-9", true);
        let set = |old: Option<Shortcut>, keys: &str| Change::Set { command: Command::SelectAll, old, keys: keys.into() };
        let changed = rewrite(text, &set(Some(mine.clone()), "cmd-8")).unwrap();
        for kept in ["// mine\n", "// undo, my way\n", "// é\n", "// last\n", "// end\n", "cmd-u"] { assert!(changed.contains(kept), "{kept:?} in {changed}"); }
        assert_eq!(keys_for(&changed, Command::SelectAll), ["cmd-a", "cmd-8"]);
        let removed = rewrite(text, &Change::Remove(mine)).unwrap();
        assert_eq!(keys_for(&removed, Command::SelectAll), ["cmd-a"]);
        assert_eq!(keys_for(&removed, Command::Undo), ["cmd-z", "cmd-u"]);
        assert!(rewrite("[ {", &set(None, "cmd-8")).is_err());
        assert!(rewrite("{}", &set(None, "cmd-8")).is_err());
    }

    #[test]
    fn changing_defaults_and_going_back() {
        let default = shortcut(Command::Save, "cmd-s", false);
        let change = Change::Set { command: Command::Save, old: Some(default.clone()), keys: "cmd-d".into() };
        let changed = rewrite("", &change).unwrap();
        assert_eq!(keys_for(&changed, Command::Save), ["cmd-d"]);
        assert!(keys_for(&changed, Command::SelectNext).is_empty(), "its keys were taken");
        // Changing it back needs no entries at all.
        let mine = shortcut(Command::Save, "cmd-d", true);
        let back = rewrite(&changed, &Change::Set { command: Command::Save, old: Some(mine.clone()), keys: "cmd-s".into() }).unwrap();
        assert!(entries(&back).is_empty(), "{back}");
        assert_eq!(shortcuts_in(&back), shortcuts_in(""));
        // Removing mine must not bring back the default it covered.
        let removed = rewrite(&changed, &Change::Remove(mine)).unwrap();
        assert!(keys_for(&removed, Command::Save).is_empty() && keys_for(&removed, Command::SelectNext).is_empty());
        let reset = rewrite(&removed, &Change::Reset(Command::Save)).unwrap();
        assert_eq!(keys_for(&reset, Command::Save), ["cmd-s"]);
    }

    #[test]
    fn the_same_keys_in_the_find_box_are_another_shortcut() {
        let in_find = |text: &str| shortcuts_in(text).into_iter().find(|s| s.keys == "cmd-g" && s.when.is_some()).map(|s| s.command);
        assert_eq!(in_find(""), Some(Command::FindNext));
        let line = shortcuts_in("").into_iter().find(|s| s.keys == "cmd-g" && s.when.is_none()).unwrap();
        for change in [Change::Remove(line.clone()), Change::Set { command: line.command, old: Some(line.clone()), keys: "f9".into() }] {
            let text = rewrite("", &change).unwrap();
            assert!(!shortcuts_in(&text).contains(&line));
            assert_eq!(in_find(&text), Some(Command::FindNext), "{text}");
        }
        assert_eq!(in_find(r#"[{ "keys": "cmd-g", "command": null, "when": "find" }]"#), None);
    }

    #[test]
    fn entries_that_make_no_sense_dont_break_the_list() {
        let set = Change::Set { command: Command::Save, old: None, keys: "f9".into() };
        let good = r#"{ "keys": "cmd-u", "command": "edit.undo" }"#;
        for list in ["null", "\"a,\\\"\"", "5, ", "[1, [2]]", good, "true /* , */", "// x,\n1 // y,\n", "", " /* [ */ ", "\"//\" , // ,\n"] {
            for list in [format!("[{list}]"), format!("// [\n[\n  {good},\n  {list}\n] // ]\n")] {
                let values = |text: &str| serde_json::from_str::<Vec<Value>>(&strip_comments(text)).unwrap_or_else(|error| panic!("{error}: {text}"));
                let after = rewrite(&list, &set).unwrap();
                assert_eq!(values(&after).len(), values(&list).len() + 1, "{after}");
                assert!(keys_for(&after, Command::Save).contains(&"f9".into()));
            }
        }
    }

    #[test]
    fn many_changes_in_a_row_stay_valid() {
        let (mut text, mut random) = ("[ { \"keys\": \"f9\", \"command\": \"edit.undo\" }, /* x */ ]".to_string(), 7usize);
        let mut below = |n: usize| { random = random.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407); (random >> 33) % n };
        for _ in 0..1500 {
            let now = shortcuts_in(&text);
            let command = Command::ALL[below(12)].0;
            let old = now.iter().filter(|s| s.command == command).nth(below(3)).cloned();
            let keys = ["f1", "f2", "cmd-s", "cmd-1", "cmd-k cmd-1", "cmd-}"][below(6)].to_string();
            let change = match (below(5), old) {
                (0, _) => Change::Reset(command),
                (1, Some(old)) => Change::Remove(old),
                (_, old) => Change::Set { command, old, keys: keys.clone() },
            };
            text = rewrite(&text, &change).unwrap_or_else(|error| panic!("{error}\n{change:?}\n{text}"));
            assert!(parse(&text).1.is_empty(), "{text}");
            let after = shortcuts_in(&text);
            match &change {
                Change::Set { .. } => assert!(after.iter().any(|s| s.command == command && s.keys == keys), "{change:?}\n{text}"),
                Change::Remove(old) => assert!(!after.iter().any(|s| s.keys == old.keys && s.when == old.when), "{change:?}\n{text}"),
                Change::Reset(_) => assert!(!after.iter().any(|s| s.command == command && s.custom)),
            }
        }
    }
}
