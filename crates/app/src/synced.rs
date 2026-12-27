//! Connects your settings, shortcuts and themes files to the sync engine.

use crate::{files::{self, Stamp}, keymap, look::{self, Layer}, jsonc};
use editor_sync::{Error, Store, Unknown, Values};
use serde_json::Value;
use std::{collections::{BTreeMap, BTreeSet}, io, path::{Path, PathBuf}, time::SystemTime};

/// Reads and changes the files in the settings folder. `this-machine.json` is left out.
#[derive(Default)]
pub struct SettingsFolder {
    /// When each file was changed that was read last, by the names of what's in it. Not when it
    /// was changed after that, which can be something else.
    changed: BTreeMap<String, SystemTime>,
}

const SETTING: &str = "settings/";
const KEYS: &str = "keys/";
const THEME: &str = "themes/";

/// The name for syncing of a setting.
pub fn setting_key(name: &str) -> String {
    format!("{SETTING}{name}")
}

fn theme_key(name: &str) -> String {
    format!("{THEME}{}", name.to_ascii_lowercase())
}

fn read(path: &Path) -> Result<Option<String>, Error> {
    Ok(read_with_time(path)?.map(|(text, _)| text))
}

/// With when this text was written, even if there's another one by now.
fn read_with_time(path: &Path) -> Result<Option<(String, Option<SystemTime>)>, Error> {
    match files::read_config_with_time(path) {
        Ok(found) => Ok(Some(found)),
        Err(error) if error.kind() == io::ErrorKind::NotFound => Ok(None),
        Err(error) => Err(Error(format!("couldn't read {}: {error}", path.display()))),
    }
}

fn mistake(file: &str, problem: String) -> Error {
    Error(format!("paused until {file} is fixed: {problem}"))
}

fn write(path: &Path, before: Option<files::Stamp>, text: &str) -> Result<(), Error> {
    let failed = |error: io::Error| Error(format!("couldn't change {}: {error}", path.display()));
    std::fs::create_dir_all(path.parent().unwrap()).map_err(failed)?;
    files::write(path, before, std::iter::once(text)).map_err(failed)?;
    Ok(())
}

fn settings(text: &str) -> Result<Values, Error> {
    let (values, problems) = look::read_layer(text);
    match problems.into_iter().next() {
        Some(problem) => Err(mistake("settings.json", problem)),
        None => Ok(values.into_iter().map(|(name, value)| (setting_key(&name), value)).collect()),
    }
}

/// What's in a file that may have mistakes in it, by the names for syncing.
#[derive(Debug, Default, PartialEq)]
pub(crate) struct Sorted {
    pub(crate) values: Values,
    /// These are there, but have a mistake.
    pub(crate) wrong: BTreeSet<String>,
    /// Mistakes that could be about anything.
    pub(crate) unclear: Vec<String>,
}

fn shortcuts(text: &str) -> Result<Values, Error> {
    keymap::synced_values(text).map_err(|problem| mistake("keybindings.json", problem))
}

/// One of the files in the settings folder that are synced.
#[derive(Clone, Debug, PartialEq)]
pub enum Shared {
    Settings,
    Shortcuts,
    Theme(String),
}

/// Where the synced files really are, because they can be links. Finding out can take a while, so
/// that's done now and then, in the background.
#[derive(Default)]
pub struct SharedFiles(Vec<(PathBuf, Shared)>);

impl SharedFiles {
    pub fn find() -> Self {
        let mut files = vec![(look::settings_file(Layer::Everywhere), Shared::Settings), (keymap::user_file(), Shared::Shortcuts)];
        files.extend(look::theme_files().unwrap_or_default().into_iter().map(|(name, path)| (path, Shared::Theme(name))));
        for (path, _) in &mut files {
            // It may not be there yet.
            let folder = path.parent().and_then(|folder| std::fs::canonicalize(folder).ok());
            let there = folder.zip(path.file_name()).map(|(folder, name)| folder.join(name));
            if let Some(real) = std::fs::canonicalize(&path).ok().or(there) {
                *path = real;
            }
        }
        SharedFiles(files)
    }

    pub fn get(&self, path: &Path) -> Option<Shared> {
        self.0.iter().find(|(other, _)| other == path).map(|(_, shared)| shared.clone())
    }
}

impl Shared {
    fn sort(&self, text: &str) -> Sorted {
        let mut sorted = Sorted::default();
        match self {
            Shared::Settings => match jsonc::object(text) {
                Ok(object) => for (name, value) in object {
                    match look::check(&name, &value) {
                        Ok(()) => drop(sorted.values.insert(setting_key(&name), value)),
                        Err(_) => drop(sorted.wrong.insert(setting_key(&name))),
                    }
                },
                Err(problem) => sorted.unclear.push(problem),
            },
            Shared::Shortcuts => return keymap::sort_synced(text),
            Shared::Theme(name) => match look::parse_theme(text) {
                Ok(_) => drop(sorted.values.insert(theme_key(name), Value::from(text))),
                Err(_) => drop(sorted.wrong.insert(theme_key(name))),
            },
        }
        sorted
    }

    /// What a save changes: each setting, and its value then. Mistakes elsewhere don't matter for
    /// this, so it also works while syncing is paused.
    pub fn changes(&self, before: &str, after: &str) -> Vec<(String, Value)> {
        let (before, now) = (self.sort(before), self.sort(after));
        // One that has a mistake wasn't removed, and doesn't have a value either. The next look at
        // everything will tell. The same if a mistake that comes or goes could be about it.
        let clear = |name: &String| {
            let in_both = before.values.contains_key(name) && now.values.contains_key(name);
            !before.wrong.contains(name) && !now.wrong.contains(name) && (in_both || before.unclear == now.unclear)
        };
        let names: BTreeSet<&String> = before.values.keys().chain(now.values.keys()).collect();
        let changed = names.into_iter().filter(|name| before.values.get(*name) != now.values.get(*name) && clear(name));
        changed.map(|name| (name.clone(), now.values.get(name).cloned().unwrap_or_default())).collect()
    }
}

/// Whether this version of the editor can use a theme from another computer.
fn is_good_theme(name: &str, text: &str) -> bool {
    let short = &name[THEME.len()..];
    look::is_theme_name(short) && theme_key(short) == name && text.len() as u64 <= look::MAX_THEME && look::parse_theme(text).is_ok()
}

/// All themes in the folder.
#[derive(Default)]
#[doc(hidden)]
pub struct Themes {
    pub values: Values,
    /// When each was changed. For those that aren't there, that's when the folder was, because
    /// removing one changes it.
    pub times: BTreeMap<String, SystemTime>,
    /// These are there, but can't be used.
    pub wrong: Vec<(String, Error)>,
}

/// `None` if there's no folder. `meanwhile` is for tests.
#[doc(hidden)]
pub fn read_themes(meanwhile: &mut dyn FnMut()) -> Result<Option<Themes>, Error> {
    let failed = |error: io::Error| Error(format!("couldn't read the themes folder: {error}"));
    let folder = || match std::fs::metadata(look::themes_folder()) {
        Err(error) if error.kind() == io::ErrorKind::NotFound => Ok(None),
        found => found.map(Some).map_err(failed),
    };
    // What's in it and its time have to belong together, so it's read again if it changes.
    for _ in 0..10 {
        let before = folder()?;
        let mut themes = Themes::default();
        themes.times.extend(before.as_ref().and_then(|folder| folder.modified().ok()).map(|time| (THEME.to_string(), time)));
        for (name, path) in look::theme_files().map_err(failed)? {
            meanwhile();
            let key = theme_key(&name);
            match read_theme(&name, &path) {
                // It can disappear between listing and reading.
                Ok(None) => {}
                Ok(Some((text, time))) => {
                    themes.times.extend(time.map(|time| (key.clone(), time)));
                    if themes.values.insert(key.clone(), Value::from(text)).is_some() {
                        themes.wrong.push((key, mistake(&format!("themes/{name}.json"), "another theme's name differs only in capitals".into())));
                    }
                }
                Err(problem) => themes.wrong.push((key, problem)),
            }
        }
        themes.values.retain(|key, _| !themes.wrong.iter().any(|(wrong, _)| wrong == key));
        if folder()?.map(|folder| Stamp::of(&folder)) == before.as_ref().map(Stamp::of) {
            return Ok(before.map(|_| themes));
        }
    }
    Err(failed(io::Error::other("another program keeps changing it")))
}

fn read_theme(name: &str, path: &Path) -> Result<Option<(String, Option<SystemTime>)>, Error> {
    let wrong = |problem| mistake(&format!("themes/{name}.json"), problem);
    if std::fs::metadata(path).is_ok_and(|file| file.len() > look::MAX_THEME) {
        return Err(wrong("it's too big".into()));
    }
    let found = read_with_time(path)?;
    if let Some((text, _)) = &found {
        look::parse_theme(text).map_err(wrong)?;
    }
    Ok(found)
}

impl SettingsFolder {
    /// Everything that's clear, all the rest, and the first problem.
    fn look(&mut self) -> (Values, Vec<Unknown>, Option<Error>) {
        let (mut values, mut unknown, mut problems) = (Values::new(), vec![], vec![]);
        self.changed.clear();
        let parse: [(_, _, _, fn(&str) -> Result<Values, Error>); 2] = [
            (SETTING, look::settings_file(Layer::Everywhere), Shared::Settings, settings),
            (KEYS, keymap::user_file(), Shared::Shortcuts, shortcuts),
        ];
        for (part, path, shared, parse) in parse {
            let (text, time) = match read_with_time(&path) {
                Ok(Some(found)) => found,
                other => {
                    problems.extend(other.err());
                    unknown.push(Unknown::Part(part.to_string()));
                    continue;
                }
            };
            self.changed.extend(time.map(|time| (part.to_string(), time)));
            match parse(&text) {
                Ok(found) => values.extend(found),
                Err(problem) => {
                    problems.push(problem);
                    let sorted = shared.sort(&text);
                    values.extend(sorted.values);
                    unknown.extend(sorted.wrong.into_iter().map(Unknown::One));
                    if !sorted.unclear.is_empty() {
                        unknown.push(Unknown::Part(part.to_string()));
                    }
                }
            }
        }
        match read_themes(&mut || ()) {
            Ok(Some(themes)) => {
                values.extend(themes.values);
                self.changed.extend(themes.times);
                for (name, problem) in themes.wrong {
                    unknown.push(Unknown::One(name));
                    problems.push(problem);
                }
            }
            other => {
                problems.extend(other.err());
                unknown.push(Unknown::Part(THEME.to_string()));
            }
        }
        (values, unknown, problems.into_iter().next())
    }
}

impl Store for SettingsFolder {
    fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> {
        let (values, unknown, problem) = self.look();
        problem.map_or(Ok((values, unknown)), Err)
    }

    fn read_partly(&mut self) -> (Values, Vec<Unknown>) {
        let (values, unknown, _) = self.look();
        (values, unknown)
    }

    fn changed_at(&self, name: &str) -> Option<SystemTime> {
        let part = [SETTING, KEYS, THEME].into_iter().find(|part| name.starts_with(part))?;
        self.changed.get(name).or_else(|| self.changed.get(part)).copied()
    }

    fn is_work(&self, name: &str) -> bool {
        name.starts_with(THEME)
    }

    /// A theme can be an evening of work. For anything else, the shared value is fine.
    fn keep_copy(&mut self, name: &str, shared: &Values) -> Result<(), Error> {
        let Some(short) = name.strip_prefix(THEME) else { return Ok(()) };
        // Then it won't replace yours.
        if shared.get(name).and_then(Value::as_str).is_some_and(|text| !is_good_theme(name, text)) {
            return Ok(());
        }
        let failed = |error: io::Error| Error(format!("couldn't keep a copy of your theme {short}: {error}"));
        let Some(path) = look::theme_file(short).map_err(failed)? else { return Ok(()) };
        let Some(text) = read(&path)? else { return Ok(()) };
        let mut themes = look::theme_files().map_err(failed)?;
        themes.retain(|(_, other)| *other != path);
        for (name, other) in &themes {
            // Kept already, for example by a sync that was interrupted. It may have been sent since.
            if shared.get(&theme_key(name)).is_none_or(|theirs| *theirs == text) && read(other)?.as_ref() == Some(&text) {
                return Ok(());
            }
        }
        let title = path.file_stem().unwrap_or_default().to_string_lossy();
        // Names can't be longer than 60.
        let title = title.get(..50).unwrap_or(&title).trim_end();
        let free = |title: &String| !shared.contains_key(&theme_key(title)) && !themes.iter().any(|(other, _)| other.eq_ignore_ascii_case(title));
        let title = (2..).map(|i| format!("{title} {i}")).find(free).unwrap();
        write(&look::themes_folder().join(format!("{title}.json")), None, &text)
    }

    fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error> {
        // Always after taking the stamp. A change from then on makes the writing fail.
        let unchanged = |now: &Values, name: &String| now.get(name) == before.get(name) && !noted(name);

        let path = look::settings_file(Layer::Everywhere);
        let stamp = files::stamp(&path);
        let old = read(&path)?.unwrap_or_default();
        let now = settings(&old)?;
        let mut text = if old.trim().is_empty() { look::new_settings_file(Layer::Everywhere) } else { old.clone() };
        let mut changed = false;
        for (name, value) in changes.range(SETTING.to_string()..).take_while(|(name, _)| name.starts_with(SETTING)) {
            let short = &name[SETTING.len()..];
            if unchanged(&now, name) && (value.is_null() || look::check(short, value).is_ok()) {
                text = jsonc::set(&text, short, Some(value).filter(|value| !value.is_null()));
                changed = true;
            }
        }
        if changed && text != old {
            write(&path, stamp, &text)?;
        }

        let path = keymap::user_file();
        let stamp = files::stamp(&path);
        let old = read(&path)?.unwrap_or_default();
        let now = shortcuts(&old)?;
        let mut text = old.clone();
        for (name, value) in changes.range(KEYS.to_string()..).take_while(|(name, _)| name.starts_with(KEYS)) {
            if unchanged(&now, name)
                && let Some(new) = keymap::with_synced_value(&text, name, value)
            {
                text = new;
            }
        }
        if text != old {
            write(&path, stamp, &text)?;
        }

        for (name, value) in changes.range(THEME.to_string()..).take_while(|(name, _)| name.starts_with(THEME)) {
            let failed = |error: io::Error| Error(format!("couldn't change a theme: {error}"));
            let path = look::theme_file(&name[THEME.len()..]).map_err(failed)?;
            let stamp = path.as_ref().and_then(|path| files::stamp(path));
            let old = match &path {
                Some(path) => read(path)?,
                None => None,
            };
            // Changed meanwhile, so the next sync looks at it again.
            if old.as_deref() != before.get(name).and_then(Value::as_str) || noted(name) {
                continue;
            }
            match (value, path, stamp) {
                (Value::Null, Some(path), Some(stamp)) => files::remove(&path, stamp).map_err(failed)?,
                (Value::String(text), path, _) => {
                    let short = &name[THEME.len()..];
                    if is_good_theme(name, text) && old.as_ref() != Some(text) {
                        // Capitals aren't synced, because computers disagree on whether they
                        // matter. A file that's here already keeps its own.
                        let title = short[..1].to_uppercase() + &short[1..];
                        let path = path.unwrap_or_else(|| look::themes_folder().join(format!("{title}.json")));
                        write(&path, stamp, text)?;
                    }
                }
                _ => {}
            }
        }
        Ok(())
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn what_a_save_changes() {
        let changes = |shared: &Shared, before: &str, after: &str| {
            let found = shared.changes(before, after).into_iter();
            found.map(|(name, value)| format!("{}={value}", name.rsplit('/').next().unwrap())).collect::<Vec<_>>().join(" ")
        };
        let settings = |before: &str, after: &str| changes(&Shared::Settings, &format!("{{ {before} }}"), &format!("{{ {after} }}"));
        let (size, tab, bad) = (r#""font_size": 14"#, r#""tab_size": 2"#, r#""oops": true"#);
        assert_eq!(settings(size, r#""font_size": 16"#), "font_size=16");
        assert_eq!(settings(size, &format!("{size}, {tab}")), "tab_size=2");
        assert_eq!(settings(&format!("{size}, {tab}"), size), "tab_size=null");
        assert_eq!(settings(size, size), "");
        // A mistake that stays, comes or goes. What isn't in both can then be the mistake itself.
        assert_eq!(settings(&format!("{bad}, {size}"), &format!("{bad}, {tab}")), "font_size=null tab_size=2");
        assert_eq!(settings(size, &format!(r#"{bad}, "font_size": 16"#)), "font_size=16");
        assert_eq!(settings(&format!(r#"{bad}, "font_size": 16"#), size), "font_size=14");
        assert_eq!(settings(size, r#""font_size": 900"#), "");
        assert_eq!(settings(r#""font_size": 900"#, size), "");
        assert_eq!(settings(size, "nonsense"), "");
        // One about something else says nothing about what's gone or new.
        assert_eq!(settings(size, r#""tab_size": 0"#), "font_size=null");
        assert_eq!(settings(r#""tab_size": 0"#, size), "font_size=14");
        assert_eq!(settings(r#""tab_size": 0"#, tab), "");
        let keys = |entries: &str| format!("[{entries}]");
        let (save, undo) = (r#"{ "keys": "f9", "command": "file.save" }"#, r#"{ "keys": "f9", "command": "edit.undo" }"#);
        let none = r#"{ "keys": "f8", "command": "no.such" }"#;
        assert_eq!(changes(&Shared::Shortcuts, &keys(save), &keys(&format!("{none}, {undo}"))), "f9=\"edit.undo\"");
        assert_eq!(changes(&Shared::Shortcuts, &keys(&format!("{none}, {save}")), &keys(none)), "f9=null");
        assert_eq!(changes(&Shared::Shortcuts, "", &keys(save)), "f9=\"file.save\"");
        assert_eq!(changes(&Shared::Shortcuts, &keys(save), &keys(none)), "f9=null");
        assert_eq!(changes(&Shared::Shortcuts, &keys(save), &keys(r#"{ "keys": "f9", "command": "file.sav" }"#)), "");
        // It could be a slip in the keys of this one.
        assert_eq!(changes(&Shared::Shortcuts, &keys(save), &keys(r#"{ "keys": "f9x-y", "command": "file.save" }"#)), "");
        let theme = Shared::Theme("Sea".into());
        assert_eq!(changes(&theme, "{}", "{ }"), "sea=\"{ }\"");
        assert_eq!(changes(&theme, "{}", "{"), "");
    }
}
