//! Remembers what's open between runs, including text that was never saved to a file.
//!
//! Unsaved text goes into files of its own. Only when they're safely on disk does
//! `session.json` start to refer to them, and only then are the old ones deleted. So
//! whenever the editor or the computer stops, a complete session is there.

use crate::files::{self, Stamp};
use editor_core::{Rope, Selection};
use serde_json::{Value, json};
use std::{
    collections::HashMap,
    fs::{self, File},
    io,
    path::{Path, PathBuf},
};

#[derive(Clone, Debug, PartialEq)]
pub struct SavedTab {
    pub path: Option<PathBuf>,
    /// The version of the file that this is based on.
    pub disk: Option<Stamp>,
    /// Only if it has changes that aren't in its file.
    pub unsaved: Option<Rope>,
    pub selections: Vec<Selection>,
    pub scroll: (f64, f64),
}

#[derive(Clone, Debug, Default, PartialEq)]
pub struct Session {
    pub tabs: Vec<SavedTab>,
    pub active: usize,
    /// The folder you chose to work in.
    pub folder: Option<PathBuf>,
    /// Recently used files, the latest first.
    pub recent: Vec<PathBuf>,
    /// Folders you worked in, the latest first.
    pub folders: Vec<PathBuf>,
    /// Left, top, width and height.
    /// Where it was on its screen, and which screen that was.
    pub window: Option<[f32; 4]>,
    pub screen: Option<String>,
}

/// More cursors than this aren't worth remembering.
const MAX_SELECTIONS: usize = 1000;
const FORMAT: u64 = 1;

/// The session's folder. Only one running editor can have it.
pub struct Store {
    folder: PathBuf,
    /// Which file holds which text, by tab and version, so unchanged text isn't written again.
    written: HashMap<(u64, u64), String>,
    /// The same for a try that failed. The session on disk doesn't refer to these.
    unused: HashMap<(u64, u64), String>,
    next: u64,
    /// Set if the last session couldn't be read, and couldn't be copied either. Then it's
    /// the only copy, so nothing may be written over it.
    frozen: bool,
    /// The latest snapshot that was written.
    latest: u64,
    /// Sessions of other editors that aren't running any more. Their unsaved text moves into
    /// this one, and they're emptied once it's safe here.
    adopted: Vec<Store>,
    lock: File,
}

impl Drop for Store {
    fn drop(&mut self) {
        // Closing isn't enough while a process that's just starting still has a copy.
        let _ = self.lock.unlock();
    }
}

impl Store {
    /// Takes the first session that no running editor has: `folder`, or else one next to it.
    pub fn open(folder: &Path) -> io::Result<Store> {
        let name = folder.file_name().unwrap_or_default().to_string_lossy().into_owned();
        let slots: Vec<PathBuf> = (1..=20).map(|i| if i == 1 { folder.to_path_buf() } else { folder.with_file_name(format!("{name}-{i}")) }).collect();
        let mut mine: Option<Store> = None;
        for slot in slots {
            // Beyond the one that's taken, only look at those that exist.
            if mine.is_some() && !slot.join("session.json").exists() {
                continue;
            }
            match (Store::take(&slot)?, &mut mine) {
                (Some(store), None) => mine = Some(store),
                (Some(store), Some(mine)) => mine.adopted.push(store),
                (None, _) => {}
            }
        }
        mine.ok_or_else(|| io::Error::other("too many editors are running"))
    }

    /// `None` if another editor that's running has it.
    pub fn take(folder: &Path) -> io::Result<Option<Store>> {
        fs::create_dir_all(folder)?;
        // Unsaved text can be private.
        use std::os::unix::fs::PermissionsExt;
        fs::set_permissions(folder, fs::Permissions::from_mode(0o700))?;
        let lock = File::create(folder.join("lock"))?;
        match lock.try_lock() {
            Ok(()) => Ok(Some(Store { folder: folder.to_path_buf(), written: HashMap::new(), unused: HashMap::new(), next: 0, frozen: false, latest: 0, adopted: vec![], lock })),
            Err(fs::TryLockError::WouldBlock) => Ok(None),
            Err(fs::TryLockError::Error(error)) => Err(error),
        }
    }

    /// Reads the last session. If part of it can't be read, everything is kept in a separate
    /// folder, and the second value says what's wrong.
    pub fn read(&mut self) -> (Session, Option<String>) {
        let (mut session, mut problem) = self.read_own();
        for other in &mut self.adopted {
            let (found, trouble) = other.read_own();
            session.tabs.extend(found.tabs.into_iter().filter(|tab| tab.unsaved.is_some()));
            problem = problem.or(trouble);
        }
        (session, problem)
    }

    fn read_own(&mut self) -> (Session, Option<String>) {
        let (session, problem) = match self.try_read() {
            Ok(result) => result,
            Err(error) => (Session::default(), Some(error.to_string())),
        };
        let Some(problem) = problem else { return (session, None) };
        let kept = match self.keep_aside() {
            Ok(folder) => format!("Everything that was saved is kept in {}", folder.display()),
            Err(error) => {
                self.frozen = true;
                format!("It's still in {}, and won't be written over ({error})", self.folder.display())
            }
        };
        (session, Some(format!("Part of your last session couldn't be restored: {problem}. {kept}")))
    }

    fn try_read(&self) -> io::Result<(Session, Option<String>)> {
        let damaged = |why: &str| io::Error::new(io::ErrorKind::InvalidData, why.to_string());
        let text = match files::read_config(&self.folder.join("session.json")) {
            Err(error) if error.kind() == io::ErrorKind::NotFound => {
                // Text without a session that refers to it was being written for the first time.
                let orphans = self.text_files()?.len();
                let problem = (orphans > 0).then(|| "some text doesn't belong to any tab".to_string());
                return Ok((Session::default(), problem));
            }
            text => text?,
        };
        let value: Value = serde_json::from_str(&text).map_err(|_| damaged("the session file is damaged"))?;
        if value["format"].as_u64() != Some(FORMAT) {
            return Err(damaged("it's from a different version of the editor"));
        }
        let mut problem = None;
        let (mut tabs, mut used) = (vec![], vec![]);
        for tab in value["tabs"].as_array().ok_or_else(|| damaged("the session file is damaged"))? {
            let path = tab["path"].as_str().map(PathBuf::from);
            let unsaved = match tab.get("text") {
                Some(Value::Null) => Ok(None),
                // Two tabs never have the same one. Then another is nobody's, and would be deleted.
                Some(Value::String(name)) if is_text_file(name) && !used.contains(name) => files::read_config(&self.folder.join(name)).map(|text| Some(Rope::from_str(&text))),
                // Its text may be there, but there's no telling which one it is.
                _ => Err(damaged("the session file is damaged")),
            };
            let unsaved = match unsaved {
                Ok(unsaved) => unsaved,
                Err(error) => {
                    let what = path.as_ref().map_or("an untitled tab".into(), |path| path.display().to_string());
                    problem = Some(format!("the unsaved text of {what} is missing ({error})"));
                    if path.is_none() {
                        continue;
                    }
                    None
                }
            };
            used.extend(tab["text"].as_str().map(str::to_string));
            let number = |value: &Value| value.as_u64().unwrap_or(0) as usize;
            let selections = tab["selections"].as_array().into_iter().flatten();
            tabs.push(SavedTab {
                path,
                disk: Stamp::from_json(&tab["disk"]),
                unsaved,
                selections: selections.map(|pair| Selection { anchor: number(&pair[0]), head: number(&pair[1]) }).collect(),
                scroll: (tab["scroll"][0].as_f64().unwrap_or(0.), tab["scroll"][1].as_f64().unwrap_or(0.)),
            });
        }
        let paths = |list: &Value| list.as_array().into_iter().flatten().filter_map(|path| Some(path.as_str()?.into())).collect();
        let window: Vec<f32> = value["window"].as_array().into_iter().flatten().filter_map(|n| Some(n.as_f64()? as f32)).collect();
        let session = Session {
            tabs,
            active: value["active"].as_u64().unwrap_or(0) as usize,
            folder: value["folder"].as_str().map(PathBuf::from),
            recent: paths(&value["recent"]),
            folders: paths(&value["folders"]),
            window: window.try_into().ok(),
            screen: value["screen"].as_str().map(str::to_string),
        };
        Ok((session, problem))
    }

    /// `versions` identifies each tab's text: the tab's id and its document's version.
    /// `number` goes up with every snapshot. One that's older than what's there is ignored.
    pub fn write(&mut self, session: &Session, versions: &[(u64, u64)], number: u64) -> io::Result<()> {
        if self.frozen {
            return Err(io::Error::other("the last session has to be kept"));
        }
        if number < self.latest {
            return Ok(());
        }
        assert_eq!(session.tabs.len(), versions.len());
        // Trying again and again must not fill the disk.
        for (_, name) in self.unused.extract_if(|version, _| !versions.contains(version)) {
            let _ = fs::remove_file(self.folder.join(name));
        }
        let mut kept = HashMap::new();
        let mut tabs = vec![];
        for (tab, version) in session.tabs.iter().zip(versions) {
            let mut name = None;
            if let Some(text) = &tab.unsaved {
                let file = match self.written.get(version).or(self.unused.get(version)) {
                    Some(file) => file.clone(),
                    None => self.write_text(text)?,
                };
                if !self.written.contains_key(version) {
                    self.unused.insert(*version, file.clone());
                }
                kept.insert(*version, file.clone());
                name = Some(file);
            }
            let selections = tab.selections.iter().take(MAX_SELECTIONS);
            tabs.push(json!({
                // A path that isn't text can't be written here. Its tab is remembered by its
                // text, if that's unsaved.
                "path": tab.path.as_ref().and_then(|path| path.to_str()),
                "disk": tab.disk.map(Stamp::to_json),
                "text": name,
                "selections": selections.map(|s| json!([s.anchor, s.head])).collect::<Vec<_>>(),
                "scroll": [tab.scroll.0, tab.scroll.1],
            }));
        }
        // The names of new files must be on disk before the session refers to them.
        File::open(&self.folder)?.sync_all()?;
        let text = |path: &PathBuf| path.to_str().map(str::to_string);
        let value = json!({
            "format": FORMAT, "tabs": tabs, "active": session.active,
            "folder": session.folder.as_ref().and_then(text),
            "recent": session.recent.iter().filter_map(text).collect::<Vec<_>>(),
            "folders": session.folders.iter().filter_map(text).collect::<Vec<_>>(),
            "window": session.window,
            "screen": session.screen,
        });
        let path = self.folder.join("session.json");
        let before = files::stamp(&path);
        let result = files::write(&path, before, std::iter::once(value.to_string().as_str()));
        // Once it's replaced, it needs the new files, also if something fails after that.
        if files::stamp(&path) != before {
            self.written.extend(self.unused.drain());
        }
        result?;
        // The new names must be on disk before the files they replace go away.
        File::open(&self.folder)?.sync_all()?;
        self.written = kept;
        self.latest = number;
        for mut other in std::mem::take(&mut self.adopted) {
            // If this fails, its text is simply offered again next time.
            let _ = other.write(&Session::default(), &[], 0);
        }
        for name in self.text_files()? {
            if !self.written.values().any(|used| *used == name) {
                fs::remove_file(self.folder.join(name))?;
            }
        }
        Ok(())
    }

    fn write_text(&mut self, text: &Rope) -> io::Result<String> {
        loop {
            let name = format!("text-{}.txt", self.next);
            self.next += 1;
            let path = self.folder.join(&name);
            // Never over one from an earlier run, which the session on disk may still need.
            if path.exists() {
                continue;
            }
            files::write(&path, None, text.chunks())?;
            return Ok(name);
        }
    }

    fn text_files(&self) -> io::Result<Vec<String>> {
        let mut names = vec![];
        for entry in fs::read_dir(&self.folder)? {
            names.extend(entry?.file_name().into_string().ok().filter(|name| is_text_file(name)));
        }
        Ok(names)
    }

    /// Copies everything to a new folder next to this one.
    fn keep_aside(&self) -> io::Result<PathBuf> {
        let mut names = self.text_files()?;
        names.push("session.json".into());
        // Copying a pipe would wait forever.
        if let Some(name) = names.iter().find(|name| fs::metadata(self.folder.join(name)).is_ok_and(|found| !found.is_file())) {
            return Err(io::Error::other(format!("{name} isn't a file")));
        }
        let name = self.folder.file_name().unwrap_or_default().to_string_lossy();
        let folder = (1..).map(|i| self.folder.with_file_name(format!("{name}-kept-{i}"))).find(|folder| !folder.exists()).unwrap();
        fs::create_dir(&folder)?;
        use std::os::unix::fs::PermissionsExt;
        fs::set_permissions(&folder, fs::Permissions::from_mode(0o700))?;
        for name in names {
            match fs::copy(self.folder.join(&name), folder.join(&name)) {
                Err(error) if error.kind() == io::ErrorKind::NotFound => {}
                Err(error) => return Err(error),
                Ok(_) => File::open(folder.join(&name))?.sync_all()?,
            }
        }
        // The originals can be removed after this, so the copies have to be on disk for real.
        File::open(&folder)?.sync_all()?;
        File::open(folder.parent().unwrap())?.sync_all()?;
        Ok(folder)
    }
}

/// Where the window was and on which screen, which is needed before anything else.
pub fn last_window(folder: &Path) -> Option<([f32; 4], Option<String>)> {
    let value: Value = serde_json::from_str(&files::read_config(&folder.join("session.json")).ok()?).ok()?;
    let numbers: Vec<f32> = value["window"].as_array()?.iter().filter_map(|n| Some(n.as_f64()? as f32)).collect();
    Some((numbers.try_into().ok()?, value["screen"].as_str().map(str::to_string)))
}

fn is_text_file(name: &str) -> bool {
    let number = name.strip_prefix("text-").and_then(|rest| rest.strip_suffix(".txt"));
    number.is_some_and(|number| !number.is_empty() && number.bytes().all(|c| c.is_ascii_digit()))
}

#[cfg(test)]
mod tests {
    use super::*;

    fn folder(name: &str) -> PathBuf {
        let folder = std::env::temp_dir().join(format!("editor-session-{}-{name}", std::process::id())).join("session");
        let _ = fs::remove_dir_all(folder.parent().unwrap());
        folder
    }
    fn tab(path: Option<&str>, unsaved: Option<&str>) -> SavedTab {
        SavedTab { path: path.map(PathBuf::from), disk: None, unsaved: unsaved.map(Rope::from_str), selections: vec![Selection { anchor: 1, head: 2 }], scroll: (0., 9.5) }
    }
    fn count(folder: &Path) -> usize {
        fs::read_dir(folder).unwrap().filter(|e| e.as_ref().unwrap().file_name().to_string_lossy().starts_with("text-")).count()
    }

    #[test]
    fn everything_comes_back() {
        let folder = folder("back");
        let file = folder.with_file_name("a.txt");
        fs::create_dir_all(folder.parent().unwrap()).unwrap();
        fs::write(&file, "x").unwrap();
        let mut one = tab(file.to_str(), Some("unsaved 漢字 🙂\r\n"));
        one.disk = files::stamp(&file);
        let session = Session { tabs: vec![one, tab(None, Some("")), tab(Some("/b"), None)], active: 1, folder: Some("/x".into()), recent: vec!["/b".into()], folders: vec!["/x".into(), "/y".into()], window: Some([1., 2., 3., 4.5]), screen: Some("x".into()) };
        let mut store = Store::take(&folder).unwrap().unwrap();
        assert!(Store::take(&folder).unwrap().is_none(), "only one at a time");
        store.write(&session, &[(1, 1), (2, 1), (3, 0)], 0).unwrap();
        drop(store);
        let mut store = Store::take(&folder).unwrap().unwrap();
        assert_eq!(store.read(), (session.clone(), None));
        assert_eq!(last_window(&folder), session.window.zip(Some(session.screen.clone())));
        // Old text is cleaned up, and unchanged text isn't written twice.
        for version in 0..5 { store.write(&session, &[(1, version), (2, 1), (3, 0)], 0).unwrap(); }
        assert_eq!(count(&folder), 2);
        assert_eq!(store.read(), (session, None));
        store.write(&Session::default(), &[], 0).unwrap();
        assert_eq!(count(&folder), 0);
    }

    #[test]
    fn stopping_at_any_point_leaves_a_complete_session() {
        let folder = folder("stop");
        let old = Session { tabs: vec![tab(None, Some("old text"))], ..Default::default() };
        let mut store = Store::take(&folder).unwrap().unwrap();
        store.write(&old, &[(1, 1)], 0).unwrap();
        // New text was written, but the session doesn't refer to it yet.
        store.write_text(&Rope::from_str("new text")).unwrap();
        drop(store);
        let mut store = Store::take(&folder).unwrap().unwrap();
        assert_eq!(store.read(), (old, None));
        // The next run must not reuse the name of a file that's still needed.
        let new = Session { tabs: vec![tab(None, Some("newer"))], ..Default::default() };
        store.write(&new, &[(1, 1)], 0).unwrap();
        assert_eq!((store.read(), count(&folder)), ((new, None), 1));
    }

    #[test]
    fn damage_never_deletes_anything() {
        let folder = folder("damage");
        let session = Session { tabs: vec![tab(None, Some("precious")), tab(Some("/a"), Some("also"))], ..Default::default() };
        let mut store = Store::take(&folder).unwrap().unwrap();
        store.write(&session, &[(1, 1), (2, 1)], 0).unwrap();
        fs::write(folder.join("session.json"), "{ \"format\": 1, oops").unwrap();
        let (found, problem) = store.read();
        assert!(found.tabs.is_empty() && problem.unwrap().contains("session-kept-1"));
        store.write(&Session::default(), &[], 0).unwrap();
        let kept: String = fs::read_dir(folder.with_file_name("session-kept-1")).unwrap().map(|e| fs::read_to_string(e.unwrap().path()).unwrap()).collect();
        assert!(kept.contains("precious") && kept.contains("also"));

        store.write(&session, &[(1, 2), (2, 2)], 0).unwrap();
        fs::remove_file(folder.join(&store.written[&(1, 2)])).unwrap();
        let (found, problem) = store.read();
        assert_eq!(found.tabs.len(), 1);
        assert_eq!(found.tabs[0].unsaved, Some("also".into()));
        assert!(problem.unwrap().contains("untitled"));
        // What's wrong with one tab says nothing about the others.
        store.write(&session, &[(1, 3), (2, 3)], 0).unwrap();
        let whole: Value = serde_json::from_str(&fs::read_to_string(folder.join("session.json")).unwrap()).unwrap();
        for (damaged, texts) in [(0, vec![Some("also")]), (1, vec![Some("precious"), None])] {
            let mut value = whole.clone();
            value["tabs"][damaged].as_object_mut().unwrap().remove("text");
            fs::write(folder.join("session.json"), value.to_string()).unwrap();
            let (found, problem) = store.read();
            assert_eq!(found.tabs.iter().map(|tab| tab.unsaved.as_ref().map(Rope::to_string)).collect::<Vec<_>>(), texts.into_iter().map(|text| text.map(str::to_string)).collect::<Vec<_>>());
            let kept = PathBuf::from(problem.unwrap().rsplit_once(" kept in ").unwrap().1);
            assert_eq!(count(&kept), 2);
        }
        // Two tabs with the same text, so the other text has none.
        let mut value = whole.clone();
        value["tabs"][1]["text"] = value["tabs"][0]["text"].clone();
        fs::write(folder.join("session.json"), value.to_string()).unwrap();
        let kept = PathBuf::from(store.read().1.unwrap().rsplit_once(" kept in ").unwrap().1);
        assert_eq!(count(&kept), 2);
        // A name that leads elsewhere is never followed. And without a proper name, there's no
        // telling which text belongs there.
        for tab in [r#"{"text":"../../secret"}"#, r#"{"text":0}"#, r#"{"txt":"text-0.txt"}"#, "5"] {
            fs::write(folder.join("session.json"), format!(r#"{{"format":1,"tabs":[{tab}]}}"#)).unwrap();
            assert!(store.read().1.is_some(), "{tab}");
        }
    }

    #[test]
    fn a_pipe_instead_of_a_file_is_reported() {
        let folder = folder("pipe");
        let session = Session { tabs: vec![tab(None, Some("precious"))], window: Some([1., 2., 3., 4.]), ..Default::default() };
        for name in ["session.json", "text-0.txt"] {
            let _ = fs::remove_dir_all(&folder);
            let mut store = Store::take(&folder).unwrap().unwrap();
            store.write(&session, &[(1, 1)], 0).unwrap();
            fs::remove_file(folder.join(name)).unwrap();
            assert!(std::process::Command::new("mkfifo").arg(folder.join(name)).status().unwrap().success());
            let (send, answer) = std::sync::mpsc::channel();
            let place = folder.clone();
            std::thread::spawn(move || send.send((last_window(&place).is_some(), store.read().1, store.write(&Session::default(), &[], 1).is_err())));
            let (window, problem, refused) = answer.recv_timeout(std::time::Duration::from_secs(20)).expect("it waits for the pipe");
            assert_eq!((window, refused), (name != "session.json", true), "{name}");
            assert!(problem.unwrap().contains("won't be written over"), "{name}");
        }
    }

    #[test]
    fn trying_again_doesnt_fill_the_disk() {
        use std::os::unix::fs::PermissionsExt;
        let folder = folder("again");
        let session = |text: &str| Session { tabs: vec![tab(None, Some(text)), tab(None, Some("other"))], ..Default::default() };
        let mut store = Store::take(&folder).unwrap().unwrap();
        store.write(&session("first"), &[(1, 1), (2, 1)], 0).unwrap();
        let allow = |mode: u32| fs::set_permissions(folder.join("session.json"), fs::Permissions::from_mode(mode)).unwrap();
        allow(0o400);
        for _ in 0..5 { assert!(store.write(&session("second"), &[(1, 2), (2, 1)], 0).is_err()); }
        assert_eq!(count(&folder), 3, "the same text needs only one file");
        for version in 3..9 { assert!(store.write(&session("typing"), &[(1, version), (2, 1)], 0).is_err()); }
        assert_eq!(count(&folder), 3, "and older text none");
        assert_eq!(store.read(), (session("first"), None), "what was saved before is still there");
        allow(0o600);
        store.write(&session("typing"), &[(1, 8), (2, 1)], 0).unwrap();
        assert_eq!((store.read().0, count(&folder)), (session("typing"), 2));
    }

    #[test]
    fn the_only_copy_and_the_latest_text_are_never_replaced() {
        use std::os::unix::fs::PermissionsExt;
        let folder = folder("frozen");
        let session = |text| Session { tabs: vec![tab(None, Some(text))], ..Default::default() };
        let mut store = Store::take(&folder).unwrap().unwrap();
        store.write(&session("newest"), &[(1, 2)], 2).unwrap();
        // A slow write of an older snapshot arrives late.
        store.write(&session("older"), &[(1, 1)], 1).unwrap();
        assert_eq!(store.read().0, session("newest"));
        fs::write(folder.join("session.json"), "damaged").unwrap();
        let parent = folder.parent().unwrap();
        fs::set_permissions(parent, fs::Permissions::from_mode(0o500)).unwrap();
        let problem = store.read().1;
        fs::set_permissions(parent, fs::Permissions::from_mode(0o700)).unwrap();
        assert!(problem.unwrap().contains("won't be written over"));
        assert!(store.write(&Session::default(), &[], 9).is_err());
        assert_eq!(count(&folder), 1);
    }

    #[test]
    fn a_second_editor_has_its_own_session_until_it_can_be_adopted() {
        let folder = folder("slots");
        let session = |text| Session { tabs: vec![tab(None, Some(text)), tab(Some("/clean"), None)], ..Default::default() };
        let mut first = Store::open(&folder).unwrap();
        let mut second = Store::open(&folder).unwrap();
        first.write(&session("first"), &[(1, 1), (2, 1)], 1).unwrap();
        second.write(&session("second"), &[(1, 1), (2, 1)], 1).unwrap();
        // The second one is still running, so it's left alone.
        drop(first);
        let mut first = Store::open(&folder).unwrap();
        assert_eq!(first.read().0.tabs.len(), 2);
        drop((first, second));
        let texts = |session: &Session| session.tabs.iter().filter_map(|tab| Some(tab.unsaved.as_ref()?.to_string())).collect::<Vec<_>>();
        // Looking isn't enough to empty it: a crash here must not lose anything.
        for _ in 0..2 {
            let mut store = Store::open(&folder).unwrap();
            assert_eq!(texts(&store.read().0), ["first", "second"]);
        }
        let mut store = Store::open(&folder).unwrap();
        let both = store.read().0;
        assert_eq!(both.tabs.len(), 3);
        store.write(&both, &[(1, 1), (2, 1), (3, 1)], 1).unwrap();
        drop(store);
        assert_eq!(texts(&Store::open(&folder).unwrap().read().0), ["first", "second"], "and only once each");
    }
}
