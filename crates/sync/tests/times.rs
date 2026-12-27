//! The latest change wins, whichever computer happens to sync first.

use editor_sync::*;
use serde_json::{Value, json};
use std::{cell::Cell, collections::BTreeMap, path::{Path, PathBuf}, process::Command, time::{Duration, SystemTime, UNIX_EPOCH}};

thread_local! {
    /// The real time, and how wrong the clock of the computer that's syncing is.
    static CLOCK: Cell<(u64, i64)> = const { Cell::new((1_800_000_000_000, 0)) };
}
fn clock() -> u64 {
    let (now, wrong) = CLOCK.get();
    now.strict_add_signed(wrong)
}
fn wait() { CLOCK.set((CLOCK.get().0 + 10, 0)); }

fn folder(name: &str) -> PathBuf {
    let folder = std::env::temp_dir().join(format!("editor-times-{}-{name}", std::process::id()));
    let _ = std::fs::remove_dir_all(&folder);
    std::fs::create_dir_all(&folder).unwrap();
    folder
}
fn server(folder: &Path) -> Remote {
    assert!(Command::new("git").current_dir(folder).args(["init", "--quiet", "--bare", "server"]).status().unwrap().success());
    Remote::new(folder.join("server").to_str().unwrap(), None, std::env::var_os("PATH").unwrap()).unwrap()
}
/// While this is on, changes arrive but nobody hears about it.
fn lose_answers(folder: &Path, on: bool) {
    use std::os::unix::fs::PermissionsExt;
    let hook = folder.join("server/hooks/post-receive");
    if on {
        std::fs::create_dir_all(hook.parent().unwrap()).unwrap();
        std::fs::write(&hook, "#!/bin/sh\nkill -9 $PPID\n").unwrap();
        std::fs::set_permissions(&hook, std::fs::Permissions::from_mode(0o755)).unwrap();
    } else {
        std::fs::remove_file(&hook).unwrap();
    }
}
fn disconnect(folder: &Path, on: bool) {
    let (server, away) = (folder.join("server"), folder.join("away"));
    if on { std::fs::rename(server, away).unwrap() } else { std::fs::rename(away, server).unwrap() }
}

#[derive(Clone)]
struct Machine {
    folder: PathBuf,
    values: Values,
    /// When each was changed, if the files say so.
    changed: BTreeMap<String, u64>,
    /// The same when it was last read.
    changed_then: BTreeMap<String, u64>,
    files_have_times: bool,
    clock_wrong_by: i64,
    /// Something you do during the next sync.
    during: Option<(String, Value)>,
    /// The same with notes, one after another.
    changes_during: Vec<(String, Value)>,
    copies: Vec<String>,
    /// One of the files has a mistake in it.
    broken: bool,
    /// Applying stops after this many changes.
    fails_after: Option<usize>,
    /// This version doesn't understand it.
    unreadable: Option<Value>,
    /// The file with all settings can be gone, which isn't the same as having none.
    can_be_gone: bool,
}

impl Store for Machine {
    fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> {
        if self.broken { return Err(Error("a mistake".into())); }
        let values = self.values.clone();
        self.changed_then = self.changed.clone();
        if let Some((key, value)) = self.during.take() { self.set(&key, value); }
        for (key, value) in std::mem::take(&mut self.changes_during) { self.change(&key, value); }
        let gone = self.can_be_gone && values.is_empty();
        Ok((values, if gone { vec![Unknown::Part("".into())] } else { vec![] }))
    }
    fn changed_at(&self, key: &str) -> Option<SystemTime> {
        self.files_have_times.then(|| UNIX_EPOCH + Duration::from_millis(*self.changed_then.get(key).unwrap_or(&0)))
    }
    fn is_work(&self, name: &str) -> bool { name.starts_with("theme") }
    fn keep_copy(&mut self, name: &str, shared: &Values) -> Result<(), Error> {
        assert!(shared.contains_key(name) && self.is_work(name));
        // As in the app.
        if shared.get(name) == self.unreadable.as_ref() && self.unreadable.is_some() { return Ok(()); }
        let text = self.values[name].clone();
        let kept = |(other, value): (&String, &Value)| other != name && *value == text && shared.get(other).is_none_or(|theirs| *theirs == text);
        if !self.values.iter().any(kept) {
            let free = (2..).map(|i| format!("{name} {i}")).find(|name| !shared.contains_key(name) && !self.values.contains_key(name)).unwrap();
            self.set(&free, text);
            self.copies.push(free);
        }
        Ok(())
    }
    fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error> {
        for (i, (key, value)) in changes.iter().enumerate() {
            if self.fails_after == Some(i) { return Err(Error("disk full".into())); }
            if self.values.get(key) != before.get(key) || noted(key) || Some(value) == self.unreadable.as_ref() { continue; }
            if value.is_null() { self.values.remove(key); } else { self.values.insert(key.clone(), value.clone()); }
        }
        Ok(())
    }
}

/// A machine that can be used while it syncs.
struct Shared<'a>(&'a std::cell::RefCell<Machine>);
impl Store for Shared<'_> {
    fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> { self.0.borrow_mut().read() }
    fn changed_at(&self, key: &str) -> Option<SystemTime> { self.0.borrow().changed_at(key) }
    fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error> { self.0.borrow_mut().apply(changes, before, noted) }
}

impl Machine {
    fn new(folder: &Path, name: &str) -> Self {
        Machine { folder: folder.join(name), values: Values::new(), changed: BTreeMap::new(), changed_then: BTreeMap::new(), files_have_times: true, clock_wrong_by: 0, during: None, changes_during: vec![], copies: vec![], broken: false, fails_after: None, unreadable: None, can_be_gone: false }
    }
    fn engine(&self) -> Sync {
        CLOCK.set((CLOCK.get().0, self.clock_wrong_by));
        Sync::new(&self.folder, "x").with_clock(clock)
    }
    fn sync(&mut self, remote: &Remote) -> Result<Report, Error> {
        wait();
        self.engine().run(remote, self, &|| true)
    }
    fn notice(&mut self) { self.engine().notice(self).unwrap(); }
    fn set(&mut self, key: &str, value: Value) {
        wait();
        if value.is_null() { self.values.remove(key); } else { self.values.insert(key.into(), value); }
        self.changed.insert(key.into(), CLOCK.get().0.strict_add_signed(self.clock_wrong_by));
    }
    /// As on the settings screen: with a note, but nobody looks at the settings yet.
    fn change(&mut self, key: &str, value: Value) {
        let note = self.engine().note(key, value.clone(), UNIX_EPOCH + Duration::from_millis(CLOCK.get().0 + 10));
        self.set(key, value);
        // All settings are in the same file.
        for time in self.changed.values_mut() { *time = CLOCK.get().0; }
        note.made();
    }
    fn get(&self, key: &str) -> Value { self.values.get(key).cloned().unwrap_or_default() }
    /// Makes this look like what versions before this one left behind.
    fn forget_times(&self, change: impl FnOnce(&mut Value)) {
        let path = self.folder.join("state.json");
        let mut state: Value = serde_json::from_str(&std::fs::read_to_string(&path).unwrap()).unwrap();
        std::fs::remove_file(self.folder.join("changes.json")).unwrap();
        for new in ["pending", "times", "arriving_times", "handled", "journal", "old"] { state.as_object_mut().unwrap().remove(new); }
        change(&mut state);
        std::fs::write(&path, state.to_string()).unwrap();
    }
}

#[test]
fn the_latest_change_wins_whoever_syncs_first() {
    for files_have_times in [true, false] {
        for older in [json!(20), Value::Null] {
            let folder = folder("latest");
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            (a.files_have_times, b.files_have_times) = (files_have_times, files_have_times);
            a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            // The file says when, even if the editor was closed. Otherwise it was noticed.
            b.set("size", older.clone());
            if !files_have_times { b.notice(); }
            a.set("size", json!(16)); a.sync(&remote).unwrap();
            b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
            assert_eq!((a.get("size"), b.get("size")), (json!(16), json!(16)), "{files_have_times} {older}");
            a.set("size", json!(1)); a.sync(&remote).unwrap();
            b.set("size", json!(2)); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
            assert_eq!((a.get("size"), b.get("size")), (json!(2), json!(2)));
        }
    }
}

#[test]
fn a_change_keeps_its_time_until_it_arrives() {
    let folder = folder("tries");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    b.files_have_times = false;
    a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.set("size", json!(20));
    disconnect(&folder, true);
    for _ in 0..3 { assert!(b.sync(&remote).is_err()); }
    disconnect(&folder, false);
    a.set("size", json!(16)); a.sync(&remote).unwrap();
    b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size")), (json!(16), json!(16)));
}

#[test]
fn the_same_value_again_is_still_a_newer_change() {
    let folder = folder("again");
    let remote = server(&folder);
    let mut machines = ["a", "b", "c"].map(|name| Machine::new(&folder, name));
    machines[0].set("size", json!(14));
    for machine in &mut machines { machine.sync(&remote).unwrap(); }
    for (i, size) in [(1, 20), (2, 16), (0, 20)] { machines[i].set("size", json!(size)); }
    for i in [1, 0, 2, 0, 1] { machines[i].sync(&remote).unwrap(); }
    assert_eq!(machines.map(|machine| machine.get("size")), [json!(20), json!(20), json!(20)]);
}

#[test]
fn changing_something_back_is_your_latest_change() {
    for tried in [true, false] {
        let folder = folder("back");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        a.set("size", json!(14)); a.set("other", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        if tried {
            a.set("size", json!(20));
            disconnect(&folder, true);
            assert!(a.sync(&remote).is_err());
            disconnect(&folder, false);
        }
        let last = a.get("size");
        b.set("size", json!(25)); b.sync(&remote).unwrap();
        a.set("size", json!(22)); a.notice();
        a.set("size", last.clone()); a.notice();
        a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        assert_eq!((a.get("size"), b.get("size")), (last.clone(), last), "{tried}");
        // What arrived isn't a change of yours, and nothing is sent again and again.
        assert_eq!((a.sync(&remote).unwrap(), b.sync(&remote).unwrap()), (Report::default(), Report::default()));
    }
}

#[test]
fn changes_can_be_noted_faster_than_they_can_be_read() {
    let folder = folder("fast");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.set("gone", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.set("size", json!(20)); b.set("gone", json!(2)); b.sync(&remote).unwrap();
    // Nobody looks in between.
    for (key, value) in [("size", json!(16)), ("size", json!(14)), ("gone", json!(3)), ("gone", Value::Null)] {
        a.change(key, value);
    }
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((&a.values, &b.values), (&Values::from([("size".into(), json!(14))]), &a.values));
    assert_eq!((a.sync(&remote).unwrap(), b.sync(&remote).unwrap()), (Report::default(), Report::default()));
}

/// The same in the middle of the last look before a sync puts something in place, and after it.
#[test]
fn changes_at_the_last_moment_are_kept() {
    for moment in ["look", "apply"] {
    let folder = folder(moment);
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.set("size", json!(20)); b.sync(&remote).unwrap();
    struct Slow(Machine, usize, &'static str);
    impl Slow {
        fn change(&mut self) {
            for size in [15, 14] {
                self.0.change("size", json!(size));
            }
        }
    }
    impl Store for Slow {
        fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> {
            let found = self.0.read();
            self.1 += 1;
            if self.1 == 2 && self.2 == "look" { self.change(); }
            found
        }
        fn changed_at(&self, key: &str) -> Option<SystemTime> { self.0.changed_at(key) }
        fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error> {
            if self.2 == "apply" { self.change(); }
            self.0.apply(changes, before, noted)
        }
    }
    let mut slow = Slow(a, 0, moment);
    slow.0.engine().run(&remote, &mut slow, &|| true).unwrap();
    assert!(slow.1 >= 2);
    let mut a = slow.0;
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size")), (json!(14), json!(14)));
    }
}

/// A look can take long, for example at a theme. What it says about a setting can be old by then.
#[test]
fn a_change_during_a_slow_look_keeps_its_own_time() {
    let folder = folder("stalled");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.set("height", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    struct Slow<'a>(&'a mut Machine, Option<Box<dyn FnOnce(&mut Machine) + 'a>>);
    impl Store for Slow<'_> {
        fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> {
            let found = self.0.read();
            if let Some(meanwhile) = self.1.take() { meanwhile(self.0); }
            found
        }
        fn changed_at(&self, key: &str) -> Option<SystemTime> { self.0.changed_at(key) }
        fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error> { self.0.apply(changes, before, noted) }
    }
    let engine = a.engine();
    let meanwhile = Box::new(|a: &mut Machine| {
        a.change("size", json!(16));
        b.set("size", json!(20)); b.sync(&remote).unwrap();
        a.change("height", json!(2));
    });
    engine.run(&remote, &mut Slow(&mut a, Some(meanwhile)), &|| true).unwrap();
    for _ in 0..2 { a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); }
    assert_eq!((a.get("size"), a.get("height")), (json!(20), json!(2)));
    assert_eq!(a.values, b.values);
}

/// A note is only in memory. What it says is needed after quitting too.
#[test]
fn changes_during_a_mistake_outlive_the_editor() {
    for (size, looks) in [json!(14), Value::Null, json!(16)].into_iter().flat_map(|size| [(size.clone(), true), (size, false)]) {
        let folder = folder("outlive");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        if !size.is_null() { a.set("size", json!(14)); }
        a.set("other", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        b.set("size", json!(20)); b.sync(&remote).unwrap();
        // It can't look, or it quits before it does.
        a.broken = looks;
        for value in [json!(16), size.clone()] {
            a.change("size", value);
            if looks { assert!(a.engine().notice(&mut a).is_err()); }
        }
        a.engine().keep_notes();
        assert_eq!(std::fs::read_dir(&a.folder).unwrap().filter(|entry| entry.as_ref().unwrap().file_name().to_string_lossy().starts_with("notes-")).count(), !looks as usize);
        // In another folder, no note belongs to it any more. That's as if it was started again.
        std::fs::rename(&a.folder, folder.join("again")).unwrap();
        a.folder = folder.join("again");
        a.broken = false;
        a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        assert_eq!((a.get("size"), b.get("size"), a.get("other")), (size.clone(), size, json!(1)), "{looks}");
        assert!(std::fs::read_dir(&a.folder).unwrap().all(|entry| !entry.unwrap().file_name().to_string_lossy().starts_with("notes-")));
        assert_eq!(a.sync(&remote).unwrap(), Report::default());
    }
}

/// It only takes one computer: what a slow look found is already old, and mustn't come back.
#[test]
fn a_slow_look_never_brings_an_old_value_back() {
    for noted in [true, false] {
        let folder = folder("old-value");
        let remote = server(&folder);
        let mut a = Machine::new(&folder, "a");
        a.set("size", json!(14)); a.set("height", json!(1)); a.sync(&remote).unwrap();
        // The first change comes before the look, with or without a note.
        if noted { a.change("size", json!(16)); } else { a.set("size", json!(16)); }
        struct Slow<'a>(&'a mut Machine, bool);
        impl Store for Slow<'_> {
            fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> {
                let found = self.0.read();
                if !std::mem::replace(&mut self.1, true) {
                    self.0.change("size", json!(18));
                    self.0.change("height", json!(2));
                }
                found
            }
            fn changed_at(&self, key: &str) -> Option<SystemTime> { self.0.changed_at(key) }
            fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error> { self.0.apply(changes, before, noted) }
        }
        let engine = a.engine();
        engine.run(&remote, &mut Slow(&mut a, false), &|| true).unwrap();
        for _ in 0..2 { a.sync(&remote).unwrap(); }
        assert_eq!((a.get("size"), a.get("height")), (json!(18), json!(2)), "{noted}");
        let mut b = Machine::new(&folder, "b");
        b.sync(&remote).unwrap();
        assert_eq!(b.values, a.values);
    }
}

/// Like the one above, but the change was made in the file, before the look, and nobody noted it.
#[test]
fn a_slow_look_never_makes_a_change_in_the_file_newer() {
    let folder = folder("in-file");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.set("height", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    a.set("size", json!(16));
    b.set("size", json!(20)); b.sync(&remote).unwrap();
    a.changes_during.push(("height".into(), json!(2)));
    for _ in 0..2 { a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); }
    assert_eq!((a.get("size"), a.get("height")), (json!(20), json!(2)));
    assert_eq!(a.values, b.values);
}

#[test]
fn a_change_that_failed_isnt_one() {
    let folder = folder("failed");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.set("size", json!(20)); b.sync(&remote).unwrap();
    wait();
    let note = a.engine().note("size", json!(16), UNIX_EPOCH + Duration::from_millis(CLOCK.get().0));
    // While it's being made, nobody touches it.
    a.sync(&remote).unwrap();
    assert_eq!(a.get("size"), json!(14));
    drop(note);
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size")), (json!(20), json!(20)));
}

#[test]
fn changes_during_the_very_first_sync_are_kept() {
    let folder = folder("very-first");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    b.set("size", json!(20)); b.sync(&remote).unwrap();
    a.set("size", json!(14));
    let shared = std::cell::RefCell::new(a);
    let calls = Cell::new(0);
    let engine = shared.borrow().engine();
    engine.run(&remote, &mut Shared(&shared), &|| {
        calls.set(calls.get() + 1);
        if calls.get() == 2 { for size in [16, 14] { shared.borrow_mut().change("size", json!(size)); } }
        true
    }).unwrap();
    let mut a = shared.into_inner();
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size")), (json!(14), json!(14)));
}

#[test]
fn what_nobody_else_had_is_never_lost() {
    let folder = folder("unshared");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    // It can be fetched from, but not sent to.
    let mut c = Machine::new(&folder, "c");
    c.set("theme", json!("c's"));
    let objects = folder.join("server/objects");
    let mode = |mode: u32| std::fs::set_permissions(&objects, std::os::unix::fs::PermissionsExt::from_mode(mode)).unwrap();
    mode(0o555);
    assert!(c.sync(&remote).is_err());
    mode(0o755);
    assert_eq!(c.get("size"), Value::Null);
    b.set("theme", json!("b's")); b.sync(&remote).unwrap();
    c.sync(&remote).unwrap();
    assert_eq!((c.get("theme"), c.copies.as_slice()), (json!("b's"), &["theme 2".to_string()][..]));
    // Once everyone has had it, the latest is enough.
    c.set("theme", json!("c's again")); a.sync(&remote).unwrap();
    b.set("theme", json!("b's again")); b.sync(&remote).unwrap(); c.sync(&remote).unwrap();
    assert_eq!((c.get("theme"), c.copies.len()), (json!("b's again"), 1));
}

#[test]
fn a_change_after_half_a_sync_is_yours() {
    let folder = folder("half");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.set("z", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.set("size", json!(20)); b.set("z", json!(2)); b.sync(&remote).unwrap();
    // The size arrives, and then the disk is full.
    struct Full(Machine);
    impl Store for Full {
        fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> { self.0.read() }
        fn changed_at(&self, key: &str) -> Option<SystemTime> { self.0.changed_at(key) }
        fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error> {
            self.0.apply(&changes.clone().into_iter().filter(|(key, _)| key == "size").collect(), before, noted)?;
            Err(Error("disk full".into()))
        }
    }
    let mut full = Full(a);
    wait();
    assert!(full.0.engine().run(&remote, &mut full, &|| true).is_err());
    let mut a = full.0;
    assert_eq!((a.get("size"), a.get("z")), (json!(20), json!(1)));
    a.notice();
    b.set("size", json!(25)); b.sync(&remote).unwrap();
    let mut quiet = a.clone();
    quiet.folder = folder.join("quiet");
    let _ = Command::new("cp").arg("-R").args([&a.folder, &quiet.folder]).status().unwrap();
    // One changes it and changes it back. The other does nothing, so it gets the 25.
    quiet.sync(&remote).unwrap();
    assert_eq!((quiet.get("size"), quiet.get("z")), (json!(25), json!(2)));
    for size in [21, 20] { a.change("size", json!(size)); }
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size"), a.get("z")), (json!(20), json!(20), json!(2)));
}

#[test]
fn a_change_is_remembered_until_its_written_down() {
    let folder = folder("journal");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.set("size", json!(20)); b.sync(&remote).unwrap();
    let mode = |mode: u32| std::fs::set_permissions(folder.join("a"), std::os::unix::fs::PermissionsExt::from_mode(mode)).unwrap();
    mode(0o555);
    for size in [16, 14] {
        a.change("size", json!(size));
        assert!(a.engine().notice(&mut a).is_err());
    }
    mode(0o755);
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size")), (json!(14), json!(14)));
}

/// Changes that both make while one of them is fetching.
#[test]
fn an_older_change_during_a_sync_never_beats_a_newer_one() {
    for back in [false, true] {
        let folder = folder("during");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        a.set("other", json!(1));
        let (shared, b) = (std::cell::RefCell::new(a), std::cell::RefCell::new(b));
        let calls = Cell::new(0);
        let engine = shared.borrow().engine();
        // The first is before it reads. The second is before it sends, so that fails, and it
        // fetches again.
        engine.run(&remote, &mut Shared(&shared), &|| {
            calls.set(calls.get() + 1);
            if calls.get() == 2 {
                let mut a = shared.borrow_mut();
                a.set("size", json!(16)); a.notice();
                if back { a.set("size", json!(14)); a.notice(); }
                let mut b = b.borrow_mut();
                for size in [20, 14] { b.set("size", json!(size)); b.notice(); }
                b.sync(&remote).unwrap();
            }
            true
        }).unwrap();
        let (mut a, mut b) = (shared.into_inner(), b.into_inner());
        for _ in 0..2 { a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); }
        assert_eq!((a.get("size"), b.get("size"), b.get("other")), (json!(14), json!(14), json!(1)), "{back}");
        let mut c = Machine::new(&folder, "c");
        c.sync(&remote).unwrap();
        assert_eq!(c.get("size"), json!(14));
    }
}

/// The look began before another computer's change, but found yours, which came after that.
#[test]
fn a_slow_look_never_makes_a_change_older() {
    let folder = folder("older");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("theme", json!("first")); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    struct Slow<'a>(&'a mut Machine, Option<Box<dyn FnOnce(&mut Machine) + 'a>>);
    impl Store for Slow<'_> {
        fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> {
            if let Some(meanwhile) = self.1.take() { meanwhile(self.0); }
            self.0.read()
        }
        fn changed_at(&self, key: &str) -> Option<SystemTime> { self.0.changed_at(key) }
        fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error> { self.0.apply(changes, before, noted) }
    }
    let engine = a.engine();
    let meanwhile = Box::new(|a: &mut Machine| {
        b.set("theme", json!("b's")); b.sync(&remote).unwrap();
        a.set("theme", json!("a's"));
    });
    engine.run(&remote, &mut Slow(&mut a, Some(meanwhile)), &|| true).unwrap();
    a.notice();
    for _ in 0..2 { a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); }
    assert_eq!((a.get("theme"), b.get("theme")), (json!("a's"), json!("a's")));
}

#[test]
fn setting_the_clock_back_hides_no_change() {
    for noted in [true, false] {
        let folder = folder("back-clock");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        b.sync(&remote).unwrap();
        a.clock_wrong_by = 3_600_000;
        a.set("size", json!(14)); a.notice(); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        a.clock_wrong_by = 0;
        b.set("size", json!(20)); b.sync(&remote).unwrap();
        let shared = std::cell::RefCell::new(a);
        let calls = Cell::new(0);
        let engine = shared.borrow().engine();
        engine.run(&remote, &mut Shared(&shared), &|| {
            calls.set(calls.get() + 1);
            if calls.get() == 2 {
                let mut a = shared.borrow_mut();
                for size in [16, 14] { if noted { a.change("size", json!(size)); } else { a.set("size", json!(size)); a.notice(); } }
            }
            true
        }).unwrap();
        let mut a = shared.into_inner();
        assert_eq!(a.get("size"), json!(14), "{noted}");
        a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        assert_eq!((a.get("size"), b.get("size")), (json!(14), json!(14)), "{noted}");
    }
}

#[test]
fn setting_the_clock_back_during_a_sync_hides_no_change() {
    let folder = folder("back-during");
    let remote = server(&folder);
    let mut a = Machine::new(&folder, "a");
    a.set("size", json!(14)); a.sync(&remote).unwrap();
    a.clock_wrong_by = 3_600_000;
    a.set("size", json!(16)); a.notice();
    let shared = std::cell::RefCell::new(a);
    let calls = Cell::new(0);
    let engine = shared.borrow().engine();
    engine.run(&remote, &mut Shared(&shared), &|| {
        calls.set(calls.get() + 1);
        if calls.get() == 2 {
            let mut a = shared.borrow_mut();
            a.clock_wrong_by = 0;
            a.set("size", json!(18)); a.notice();
        }
        true
    }).unwrap();
    let mut a = shared.into_inner();
    for _ in 0..2 { a.sync(&remote).unwrap(); }
    assert_eq!(a.get("size"), json!(18));
    let mut b = Machine::new(&folder, "b");
    b.sync(&remote).unwrap();
    assert_eq!(b.get("size"), json!(18));
}

/// Without notes, as if you've edited the file yourself.
#[test]
fn a_value_that_couldnt_arrive_can_be_yours_later() {
    let folder = folder("couldnt");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.set("size", json!(20)); b.sync(&remote).unwrap();
    struct ReadOnly(Machine);
    impl Store for ReadOnly {
        fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> { self.0.read() }
        fn changed_at(&self, key: &str) -> Option<SystemTime> { self.0.changed_at(key) }
        fn apply(&mut self, _: &Values, _: &Values, _: &dyn Fn(&str) -> bool) -> Result<(), Error> { Err(Error("read-only".into())) }
    }
    let mut stuck = ReadOnly(a);
    assert!(stuck.0.engine().run(&remote, &mut stuck, &|| true).is_err());
    let mut a = stuck.0;
    a.notice();
    b.set("size", json!(25)); b.sync(&remote).unwrap();
    a.set("size", json!(20)); a.notice();
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size")), (json!(20), json!(20)));
}

#[test]
fn a_sync_never_replaces_what_you_changed_since_it_began() {
    let folder = folder("since");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.set("size", json!(20)); b.sync(&remote).unwrap();
    // While it fetches the 20, you try 16 and go back to 14.
    let shared = std::cell::RefCell::new(a);
    let calls = Cell::new(0);
    let engine = shared.borrow().engine();
    engine.run(&remote, &mut Shared(&shared), &|| {
        calls.set(calls.get() + 1);
        if calls.get() == 2 {
            let mut a = shared.borrow_mut();
            for size in [16, 14] { a.set("size", json!(size)); a.notice(); }
        }
        true
    }).unwrap();
    assert!(calls.get() >= 2);
    let mut a = shared.into_inner();
    assert_eq!(a.get("size"), json!(14));
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size")), (json!(14), json!(14)));
}

/// All settings are in one file, so its time isn't enough. What matters is that each change is
/// written down when it's made, even while a sync is waiting for the network.
#[test]
fn a_change_during_a_slow_sync_isnt_made_newer_by_the_next_one() {
    let folder = folder("slow");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.files_have_times = false;
    a.set("size", json!(14)); a.set("height", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    a.set("theme", json!("sea"));
    let (mut waiting, engine, mut calls) = (a.clone(), a.engine(), 0);
    let calls = std::cell::RefCell::new((&mut a, &mut calls));
    let result = engine.run(&remote, &mut waiting, &|| {
        let (a, calls) = &mut *calls.borrow_mut();
        **calls += 1;
        // It has begun, and then the connection is gone.
        if **calls == 2 { a.set("size", json!(20)); a.notice(); }
        **calls < 2
    });
    assert_eq!(result.unwrap_err().0, TURNED_OFF);
    drop(calls);
    b.set("size", json!(25)); b.sync(&remote).unwrap();
    a.set("height", json!(2)); a.notice();
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((a.get("size"), b.get("size"), b.get("height")), (json!(25), json!(25), json!(2)));
}

#[test]
fn a_wrong_clock_never_hides_a_change_you_saw() {
    for wrong in [-3_600_000, 3_600_000] {
        let folder = folder("clock");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        a.clock_wrong_by = wrong;
        for i in 0..3 {
            a.set("size", json!(i)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            assert_eq!(b.get("size"), json!(i), "{wrong}");
            b.set("size", json!(i + 100)); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
            assert_eq!(a.get("size"), json!(i + 100), "{wrong}");
        }
    }
}

#[test]
fn joining_loses_nothing() {
    let folder = folder("join");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    // The answer to the very first sync got lost, and then you changed it.
    a.set("size", json!(14)); a.set("old", json!(1)); a.set("theme", json!("a's")); a.set("same", json!(1));
    lose_answers(&folder, true);
    assert!(a.sync(&remote).is_err());
    lose_answers(&folder, false);
    a.set("size", json!(20)); a.sync(&remote).unwrap();
    assert_eq!(a.get("size"), 20);
    a.set("old", Value::Null); a.sync(&remote).unwrap();
    // What's shared wins, but something else with the same name is kept. A setting that others
    // have removed isn't shared, so yours stays.
    for (key, value) in [("size", json!(8)), ("old", json!(2)), ("theme", json!("b's")), ("same", json!(1))] { b.set(key, value); }
    b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
    assert_eq!(b.copies, ["theme 2"]);
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
    assert_eq!(b.values, Values::from([("size".into(), json!(20)), ("old".into(), json!(2)), ("theme".into(), json!("a's")), ("theme 2".into(), json!("b's")), ("same".into(), json!(1))]));
    assert_eq!(a.values, b.values);
    assert!(a.copies.is_empty());
}

#[test]
fn what_earlier_versions_left_behind_still_counts() {
    for (connected, lost) in [(true, false), (false, false), (true, true)] {
        let folder = folder("before");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        // Those versions could give a change a time in the future.
        b.clock_wrong_by = 60_000;
        b.set("size", json!(14)); b.set("gone", json!(1)); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
        b.clock_wrong_by = 0;
        a.set("size", json!(15)); a.set("gone", Value::Null);
        a.forget_times(|state| if lost { state["leaving"] = json!({ "size": { "value": 15, "time": [CLOCK.get().0, 0] } }) });
        b.forget_times(|_| ());
        if !connected {
            disconnect(&folder, true);
            assert!(a.sync(&remote).is_err());
            disconnect(&folder, false);
        }
        a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        assert_eq!((&a.values, &b.values), (&Values::from([("size".into(), json!(15))]), &a.values.clone()), "{connected} {lost}");
        assert_eq!((a.sync(&remote).unwrap(), b.sync(&remote).unwrap()), (Report::default(), Report::default()));
        b.set("size", json!(16)); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
        assert_eq!(a.get("size"), 16);
    }
}

/// The version before said nothing about when. The files do, also about what's gone from them.
#[test]
fn a_removal_from_an_earlier_version_isnt_newer_than_it_is() {
    for (later, expected) in [(true, json!(18)), (false, Value::Null)] {
        let folder = folder("removal");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        if later { a.set("size", Value::Null); }
        b.set("size", json!(18)); b.sync(&remote).unwrap();
        if !later { a.set("size", Value::Null); }
        a.forget_times(|_| ());
        a.notice();
        a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        assert_eq!((a.get("size"), b.get("size")), (expected.clone(), expected), "{later}");
    }
}

/// The first sync after updating may have to wait, and what you do until then counts too.
#[test]
fn changing_back_counts_before_the_first_sync_of_a_new_version() {
    // Whether a sync was tried before, and whether anything has looked at the settings.
    std::thread::scope(|scope| for (tried, looked) in [(true, true), (false, true), (false, false)] { scope.spawn(move || {
        // Setting it to what it was isn't a change, unless you did that on the settings screen.
        for (changes, noted, expected) in [(&[16, 14][..], false, 14), (&[16, 14], true, 14), (&[14], false, 20), (&[], false, 20)] {
            // Without a look in between, nobody can know that a file was changed twice.
            if !looked && !noted && changes.len() == 2 { continue; }
            let folder = folder(&format!("before-back-{tried}-{looked}"));
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            a.forget_times(|_| ());
            if looked { a.notice(); }
            if tried {
                disconnect(&folder, true);
                assert!(a.sync(&remote).is_err());
                disconnect(&folder, false);
            }
            b.set("size", json!(20)); b.sync(&remote).unwrap();
            for size in changes {
                if noted { a.change("size", json!(size)); } else { a.set("size", json!(size)); }
                if looked { a.notice(); }
            }
            a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            assert_eq!((a.get("size"), b.get("size")), (json!(expected), json!(expected)), "{tried} {looked} {noted} {changes:?}");
            assert_eq!((a.sync(&remote).unwrap(), b.sync(&remote).unwrap()), (Report::default(), Report::default()));
        }
    }); });
}

/// The file can already have the new value while the save is still finishing. You made that change
/// before the save, not when a slow disk had written it.
#[test]
fn a_save_that_takes_long_counts_from_its_start() {
    for finished in [true, false] {
        let folder = folder("slow-save");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        a.set("size", json!(14)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        wait();
        let note = a.engine().note("size", json!(16), UNIX_EPOCH + Duration::from_millis(CLOCK.get().0));
        b.set("size", json!(20)); b.sync(&remote).unwrap();
        a.set("size", json!(16));
        a.sync(&remote).unwrap();
        if finished { note.made(); } else { drop(note); }
        for _ in 0..2 { a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); }
        assert_eq!((a.get("size"), b.get("size")), (json!(20), json!(20)), "{finished}");
        assert_eq!((a.sync(&remote).unwrap(), b.sync(&remote).unwrap()), (Report::default(), Report::default()));
    }
}

/// Whatever you did just before that. A file that's gone is made again, without restarting.
#[test]
fn a_file_deleted_right_after_a_change_comes_back() {
    for (noticed, ways) in [(false, 1), (true, 1), (false, 3)] {
        let folder = folder("gone");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        a.can_be_gone = true;
        a.set("size", json!(22)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        for i in 0..ways { a.change("size", json!(24 + i)); }
        a.values.clear();
        if noticed { a.notice(); }
        a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        assert_eq!((a.get("size"), &a.values), (json!(22), &b.values), "{noticed} {ways}");
        assert_eq!((a.sync(&remote).unwrap(), b.sync(&remote).unwrap()), (Report::default(), Report::default()));
        // And your next change is an ordinary one.
        a.change("size", json!(30)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        assert_eq!((a.get("size"), b.get("size")), (json!(30), json!(30)));
    }
}

/// Without the journal, nothing says that a setting was changed, so it wasn't.
#[test]
fn a_lost_journal_makes_nothing_newer() {
    for damage in ["", "{ nonsense", "gone"] {
        let folder = folder("journal-lost");
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        a.set("size", json!(14)); a.set("height", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        b.set("size", json!(20)); b.sync(&remote).unwrap();
        let journal = a.folder.join("changes.json");
        if damage == "gone" { std::fs::remove_file(&journal).unwrap() } else { std::fs::write(&journal, damage).unwrap() }
        // Everything is in one file, so that's later now for both.
        a.set("height", json!(2)); a.changed.insert("size".into(), CLOCK.get().0);
        a.notice();
        assert_eq!(a.sync(&remote).unwrap().sent, 1, "{damage}");
        b.sync(&remote).unwrap();
        assert_eq!((a.get("size"), a.get("height")), (json!(20), json!(2)), "{damage}");
        assert_eq!(a.values, b.values);
        // And from then on it counts again.
        a.set("size", json!(21)); a.notice(); a.set("size", json!(20)); a.notice();
        assert_eq!(a.sync(&remote).unwrap().sent, 1);
    }
}

/// Both make something under the same name before they see each other's.
#[test]
fn work_with_the_same_name_is_kept_on_both() {
    for (first, second) in [("a", "b"), ("b", "a")] {
        for (removed, during) in [(false, false), (true, false), (false, true)] {
            let folder = folder("same-name");
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.set("size", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            for name in [first, second] {
                let machine = if name == "a" { &mut a } else { &mut b };
                machine.set("themes/mine", json!(name)); machine.notice();
            }
            if removed { b.set("themes/mine", Value::Null); b.notice(); }
            a.sync(&remote).unwrap();
            if during { b.changes_during.push(("themes/mine".into(), json!("b, better"))); }
            for _ in 0..2 { b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); }
            assert_eq!((a.get("themes/mine"), b.get("themes/mine")), (json!("a"), json!("a")), "{first} {removed} {during}");
            assert_eq!((a.copies.len(), b.copies.len()), (0, !removed as usize), "{first} {removed} {during}");
            // Once both have seen it, the latest wins.
            b.set("themes/mine", json!("changed")); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
            assert_eq!((a.get("themes/mine"), a.copies.len()), (json!("changed"), 0));
        }
    }
}

/// The first sync doesn't always succeed at once, and you may go on with your theme meanwhile.
#[test]
fn joining_never_replaces_work_with_the_same_name() {
    std::thread::scope(|scope| for problem in ["none", "during", "push", "apply"] { scope.spawn(move || {
        for then in [Value::Null, json!("b"), json!("b, better")] {
            let folder = folder(&format!("join-{problem}"));
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.set("themes/mine", json!("a")); a.sync(&remote).unwrap();
            b.set("themes/mine", json!("b")); b.set("size", json!(1));
            match problem {
                "during" => b.changes_during.push(("themes/mine".into(), then.clone())),
                "push" => interrupt_pushes(&folder, true),
                "apply" => b.fails_after = Some(0),
                _ => {}
            }
            assert_eq!(b.sync(&remote).is_ok(), ["none", "during"].contains(&problem));
            interrupt_pushes(&folder, false);
            b.fails_after = None;
            if ["push", "apply"].contains(&problem) && then != "b" { b.set("themes/mine", then.clone()); b.notice(); }
            for _ in 0..3 { b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); }
            let about = format!("{problem} {then}");
            assert_eq!((a.get("themes/mine"), &a.values), (json!("a"), &b.values), "{about}");
            let copies: Vec<_> = a.values.iter().filter(|(name, _)| name.starts_with("themes/mine ")).map(|(_, value)| value.clone()).collect();
            // What you've removed yourself needs no copy, unless it was made before that.
            let last = if problem == "none" { json!("b") } else { then };
            assert!(copies == [last.clone()] || last.is_null() && copies.is_empty() || problem == "apply" && copies[0] == "b" && copies.len() <= 2, "{about}: {copies:?}");
        }
    }); });
}

/// Yours has arrived, but this computer doesn't know. Then the others' came after it, and the latest wins.
#[test]
fn work_that_arrived_unnoticed_isnt_new() {
    std::thread::scope(|scope| for way in ["known", "answer", "apply", "during", "twice"] { scope.spawn(move || {
        for (last, noticed) in [(Value::Null, false), (Value::Null, true), (json!("b3"), false), (json!("b3"), true)] {
            let folder = folder(&format!("arrived-{way}"));
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.set("size", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            if way == "apply" { a.set("size", json!(2)); a.sync(&remote).unwrap(); b.fails_after = Some(0); }
            b.set("themes/mine", json!("b1"));
            if way == "during" { b.changes_during.push(("themes/mine".into(), json!("b2"))); }
            if ["answer", "twice"].contains(&way) { lose_answers(&folder, true); }
            assert_eq!(b.sync(&remote).is_ok(), ["known", "during"].contains(&way));
            if ["answer", "twice"].contains(&way) { lose_answers(&folder, false); }
            b.fails_after = None;
            a.sync(&remote).unwrap();
            assert_eq!(a.get("themes/mine"), "b1");
            a.set("themes/mine", json!("a2")); a.sync(&remote).unwrap();
            b.set("themes/mine", last.clone());
            if noticed { b.notice(); }
            if way == "twice" { interrupt_pushes(&folder, true); assert!(b.sync(&remote).is_err()); interrupt_pushes(&folder, false); }
            for _ in 0..3 { b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); }
            assert_eq!((a.get("themes/mine"), b.get("themes/mine")), (last.clone(), last.clone()), "{way} {noticed}");
            assert!(a.copies.is_empty() && b.copies.is_empty(), "{way} {noticed}");
        }
    }); });
}

/// The other way around: theirs is the latest, so your edit before that is gone, as always. No copy.
#[test]
fn an_edit_of_work_that_arrived_unnoticed_isnt_new_either() {
    for way in ["known", "answer", "during"] {
        for theirs in [json!("a2"), Value::Null] {
            let folder = folder("arrived-edit");
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.set("size", json!(1)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            b.set("themes/mine", json!("b1"));
            if way == "during" { b.changes_during.push(("themes/mine".into(), json!("b2"))); }
            if way == "answer" { lose_answers(&folder, true); }
            assert_eq!(b.sync(&remote).is_ok(), way != "answer");
            if way == "answer" { lose_answers(&folder, false); }
            if way != "during" { b.set("themes/mine", json!("b2")); b.notice(); }
            a.sync(&remote).unwrap();
            a.set("themes/mine", theirs.clone()); a.sync(&remote).unwrap();
            for _ in 0..3 { b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); }
            assert_eq!((a.get("themes/mine"), &a.values), (theirs.clone(), &b.values), "{way} {theirs}");
            assert!(a.copies.is_empty() && b.copies.is_empty(), "{way} {theirs}: {:?}", b.values);
        }
    }
}

/// Also if this computer goes on changing it, and can't put theirs in place at first.
#[test]
fn work_that_arrived_unnoticed_isnt_new_later_either() {
    std::thread::scope(|scope| for first in ["during", "answer"] { for second in ["none", "during", "unreadable"] { scope.spawn(move || {
        for (who, last) in [("b", Value::Null), ("b", json!("b9")), ("a", Value::Null)] {
            let folder = folder(&format!("arrived-later-{first}-{second}"));
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            b.set("themes/mine", json!("b1")); b.notice();
            if first == "during" { b.changes_during.push(("themes/mine".into(), json!("b2"))); b.sync(&remote).unwrap(); }
            if first == "answer" {
                lose_answers(&folder, true); assert!(b.sync(&remote).is_err()); lose_answers(&folder, false);
                b.set("themes/mine", json!("b2")); b.notice();
            }
            a.sync(&remote).unwrap();
            assert_eq!(a.get("themes/mine"), "b1");
            a.set("themes/mine", json!("a2")); a.sync(&remote).unwrap();
            if second == "unreadable" { b.unreadable = Some(json!("a2")); }
            if second == "during" { b.changes_during.push(("themes/mine".into(), json!("b3"))); }
            if second != "none" { b.sync(&remote).unwrap(); }
            let machine = if who == "a" { &mut a } else { &mut b };
            machine.set("themes/mine", last.clone()); machine.notice();
            for _ in 0..2 { a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); }
            assert_eq!((a.get("themes/mine"), b.get("themes/mine")), (last.clone(), last.clone()), "{first} {second} {who} {last}");
            assert!(a.copies.is_empty() && b.copies.is_empty(), "{first} {second} {who} {last}: {:?}", b.values);
        }
    }); } });
}

/// Once this computer has seen the removal, it's another one, whatever was sent before.
#[test]
fn work_made_again_after_a_removal_is_new() {
    std::thread::scope(|scope| for way in ["plain", "during", "answer", "apply"] { scope.spawn(move || {
        for b_first in [false, true] {
            let folder = folder(&format!("made-again-{way}"));
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
            b.set("themes/mine", json!("b1"));
            if way == "during" { b.changes_during.push(("themes/mine".into(), json!("b2"))); }
            if way == "answer" { lose_answers(&folder, true); }
            assert_eq!(b.sync(&remote).is_ok(), way != "answer");
            if way == "answer" { lose_answers(&folder, false); }
            a.sync(&remote).unwrap();
            a.set("themes/mine", Value::Null); a.set("zoom", json!(1)); a.sync(&remote).unwrap();
            if way == "apply" { b.fails_after = Some(1); }
            assert_eq!(b.sync(&remote).is_ok(), way != "apply");
            b.fails_after = None;
            assert_eq!(b.get("themes/mine"), Value::Null);
            if b_first { b.set("themes/mine", json!("b7")); b.notice(); }
            a.set("themes/mine", json!("a7")); a.sync(&remote).unwrap();
            if !b_first { b.set("themes/mine", json!("b7")); b.notice(); }
            for _ in 0..2 { b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); }
            assert_eq!((a.get("themes/mine"), a.get("themes/mine 2"), &a.values), (json!("a7"), json!("b7"), &b.values), "{way} {b_first}");
        }
    }); });
}

/// What this computer sent long ago says nothing about what the others have made of it since.
#[test]
fn coming_back_to_a_repository_replaces_no_work() {
    std::thread::scope(|scope| for problem in ["none", "push", "apply"] { scope.spawn(move || {
        for last in [json!("b9"), Value::Null] {
            let folder = folder(&format!("back-{problem}"));
            let remote = server(&folder);
            std::fs::create_dir_all(folder.join("two")).unwrap();
            let two = server(&folder.join("two"));
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            b.set("themes/mine", json!("b0")); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
            b.sync(&two).unwrap();
            a.set("themes/mine", json!("a5")); a.sync(&remote).unwrap();
            b.set("themes/mine", json!("b8")); b.set("size", json!(3));
            interrupt_pushes(&folder, problem == "push");
            if problem == "apply" { b.fails_after = Some(0); }
            assert_eq!(b.sync(&remote).is_ok(), problem == "none");
            interrupt_pushes(&folder, false); b.fails_after = None;
            if problem != "none" { b.set("themes/mine", last.clone()); b.notice(); }
            for _ in 0..3 { b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); }
            assert_eq!((a.get("themes/mine"), &a.values), (json!("a5"), &b.values), "{problem} {last}");
            assert!(last.is_null() || a.values.values().any(|value| *value == if problem == "none" { "b8" } else { "b9" }), "{problem}");
        }
    }); });
}

/// Someone else's was removed, and it only had the same name.
#[test]
fn a_removal_isnt_about_other_work_with_that_name() {
    for joined in [true, false] {
        for (case, kept) in [("before", true), ("after", true), ("seen", false), ("arrived", false)] {
            let folder = folder("removal-name");
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.set("size", json!(1)); a.sync(&remote).unwrap();
            if joined { b.sync(&remote).unwrap(); }
            if case == "arrived" {
                b.set("themes/mine", json!("b"));
                lose_answers(&folder, true); assert!(b.sync(&remote).is_err()); lose_answers(&folder, false);
                a.sync(&remote).unwrap();
            } else {
                a.set("themes/mine", json!("a")); a.sync(&remote).unwrap();
                if case == "seen" { b.sync(&remote).unwrap(); }
                if case == "before" { b.set("themes/mine", json!("b")); b.notice(); }
            }
            a.set("themes/mine", Value::Null); a.sync(&remote).unwrap();
            if case == "after" { b.set("themes/mine", json!("b")); b.notice(); }
            for _ in 0..3 { b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); }
            let expected = if kept { json!("b") } else { Value::Null };
            assert_eq!((a.get("themes/mine"), b.get("themes/mine")), (expected.clone(), expected), "{joined} {case}");
            assert_eq!((a.copies.len(), b.copies.len()), (0, 0), "{joined} {case}");
        }
    }
}

/// The connection is lost while sending, and then the power.
#[test]
fn what_an_interrupted_push_leaves_behind_does_no_harm() {
    std::thread::scope(|scope| for damage in ["", "nonsense", "gone"] { scope.spawn(move || {
        // Each new file on its own, and then all of them.
        for only in [Some(0), Some(1), Some(2), Some(3), None] {
            let folder = folder(&format!("interrupted-{damage}"));
            let remote = server(&folder);
            let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
            a.set("size", json!(1)); a.sync(&remote).unwrap(); b.set("mine", json!(1)); b.sync(&remote).unwrap();
            let copy = b.folder.join("repository");
            let before = objects(&copy);
            b.set("mine", json!(2));
            interrupt_pushes(&folder, true);
            assert!(b.sync(&remote).is_err());
            interrupt_pushes(&folder, false);
            let new: Vec<_> = objects(&copy).into_iter().filter(|file| !before.contains(file)).collect();
            assert_eq!(new.len(), 4);
            for (_, file) in new.iter().enumerate().filter(|(i, _)| only.is_none_or(|only| only == *i)) {
                std::fs::remove_file(file).unwrap();
                if damage != "gone" { std::fs::write(file, damage).unwrap(); }
            }
            // Without the change getting another time, it's the same files again.
            b.sync(&remote).unwrap_or_else(|problem| panic!("{damage} {only:?}: {problem}"));
            a.sync(&remote).unwrap();
            assert_eq!(a.get("mine"), json!(2));
        }
    }); });
}

/// Then it's not about the copy here, whatever oddities others have pushed.
#[test]
fn a_refused_push_keeps_the_copy_and_says_why() {
    let folder = folder("refused");
    let remote = server(&folder);
    let mut a = Machine::new(&folder, "a");
    a.set("size", json!(1)); a.sync(&remote).unwrap();
    // A commit without a proper date, as some tools have made. Git's own check calls that an error.
    let server = folder.join("server");
    let odd = Command::new("sh").current_dir(&server).arg("-c").arg(r#"
        branch=$(git for-each-ref --format='%(refname)' refs/heads)
        commit=$(printf 'tree %s\nparent %s\nauthor x <x> 0001 +0000\ncommitter x <x> 0001 +0000\n\nx\n' $(git rev-parse "$branch^{tree}" "$branch") | git hash-object -t commit -w --literally --stdin)
        git update-ref "$branch" "$commit"; ! git fsck
    "#).output().unwrap();
    assert!(odd.status.success(), "{odd:?}");
    a.set("size", json!(2));
    let kept = a.folder.join("repository/kept");
    std::fs::write(&kept, "").unwrap();
    let hook = server.join("hooks/pre-receive");
    std::fs::write(&hook, "#!/bin/sh\nexit 1\n").unwrap();
    std::fs::set_permissions(&hook, std::os::unix::fs::PermissionsExt::from_mode(0o755)).unwrap();
    for _ in 0..2 { assert_eq!(a.sync(&remote).unwrap_err().0, "you can read that repository, but not change it"); }
    assert!(kept.exists());
    std::fs::remove_file(&hook).unwrap();
    assert_eq!(a.sync(&remote).unwrap().sent, 1);
}

/// Three computers, with lost connections and answers, and changes during a sync. In the end all
/// have the latest change to each setting.
#[test]
fn random_use_ends_with_the_latest_changes() {
    std::thread::scope(|scope| for seed in 1..=6u64 { scope.spawn(move || {
        let mut random = seed.wrapping_mul(0x9E37_79B9_7F4A_7C15);
        let mut below = |n: u64| { random ^= random << 13; random ^= random >> 7; random ^= random << 17; random % n };
        let folder = folder(&format!("random-{seed}"));
        let remote = server(&folder);
        let mut machines: Vec<Machine> = (0..3).map(|i| Machine::new(&folder, &format!("m{i}"))).collect();
        for machine in &mut machines { machine.sync(&remote).unwrap(); }
        let mut latest = Values::new();
        for _ in 0..30 {
            let machine = &mut machines[below(3) as usize];
            let (key, value) = (format!("k{}", below(4)), if below(5) == 0 { Value::Null } else { json!(below(3)) });
            let changes = machine.get(&key) != value;
            match below(10) {
                0..=4 if changes => {
                    // While it's running, the editor looks after every change, or makes a note.
                    if below(2) == 0 {
                        machine.change(&key, value.clone());
                    } else {
                        machine.set(&key, value.clone());
                        machine.notice();
                    }
                    latest.insert(key, value);
                }
                5 => {
                    lose_answers(&folder, true);
                    let _ = machine.sync(&remote);
                    lose_answers(&folder, false);
                }
                6 => {
                    disconnect(&folder, true);
                    assert!(machine.sync(&remote).is_err());
                    disconnect(&folder, false);
                }
                8 => {
                    machine.fails_after = Some(below(2) as usize);
                    let _ = machine.sync(&remote);
                    machine.fails_after = None;
                    if below(2) == 0 { machine.notice(); }
                }
                9 if below(2) == 0 => {
                    // Something changes while there's a mistake in a file, and it's started again.
                    machine.broken = true;
                    for _ in 0..1 + below(3) {
                        let (key, value) = (format!("k{}", below(4)), if below(5) == 0 { Value::Null } else { json!(below(3)) });
                        machine.change(&key, value.clone());
                        latest.insert(key, value);
                    }
                    if below(2) == 0 { assert!(machine.engine().notice(machine).is_err()); } else { machine.engine().keep_notes(); }
                    machine.broken = false;
                    let again = folder.join(format!("again-{}", below(u64::MAX)));
                    if machine.folder.exists() { std::fs::rename(&machine.folder, &again).unwrap(); }
                    machine.folder = again;
                }
                7 if below(2) == 0 => {
                    for _ in 0..1 + below(3) {
                        let (key, value) = (format!("k{}", below(4)), if below(5) == 0 { Value::Null } else { json!(below(3)) });
                        machine.changes_during.push((key.clone(), value.clone()));
                        latest.insert(key, value);
                    }
                    machine.sync(&remote).unwrap();
                }
                7 if changes => {
                    machine.during = Some((key.clone(), value.clone()));
                    machine.sync(&remote).unwrap();
                    latest.insert(key, value);
                    machine.notice();
                }
                _ => drop(machine.sync(&remote).unwrap()),
            }
        }
        for _ in 0..2 { for machine in &mut machines { machine.sync(&remote).unwrap(); } }
        latest.retain(|_, value| !value.is_null());
        for machine in &machines { assert_eq!(machine.values, latest, "seed {seed}"); }
    }); });
}

/// Git's own files in a repository.
fn objects(repository: &Path) -> Vec<PathBuf> {
    let inside = |folder: &Path| std::fs::read_dir(folder).unwrap().map(|entry| entry.unwrap().path()).collect::<Vec<_>>();
    let folders = inside(&repository.join("objects")).into_iter().filter(|path| path.file_name().unwrap().len() == 2);
    let mut files: Vec<_> = folders.flat_map(|folder| inside(&folder)).collect();
    files.sort();
    files
}

/// The server hangs up before it has taken anything.
fn interrupt_pushes(folder: &Path, interrupt: bool) {
    let hook = folder.join("server/hooks/pre-receive");
    if interrupt {
        std::fs::write(&hook, "#!/bin/sh\nkill -9 $PPID\n").unwrap();
        std::fs::set_permissions(&hook, std::os::unix::fs::PermissionsExt::from_mode(0o755)).unwrap();
    } else {
        let _ = std::fs::remove_file(&hook);
    }
}

/// Git's own files, each emptied or removed while there's something to send.
#[test]
fn any_damaged_file_in_the_copy_is_made_again() {
    // They run side by side, because each takes a while.
    const PARTS: usize = 6;
    std::thread::scope(|scope| for part in 0..PARTS { scope.spawn(move || {
        let folder = folder(&format!("objects-{part}"));
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        a.set("size", json!(0)); a.sync(&remote).unwrap(); b.set("mine", json!(0)); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
        let copy = b.folder.join("repository");
        let count = objects(&copy).len();
        assert!(count > PARTS);
        for i in (0..2 * count).filter(|i| i % PARTS == part) {
            // The copy may have been made again since, with other files.
            let files = objects(&copy);
            let file = &files[i / 2 % files.len()];
            std::fs::remove_file(file).unwrap();
            if i % 2 == 0 { std::fs::write(file, "").unwrap(); }
            b.set("mine", json!(100 + i));
            b.sync(&remote).unwrap_or_else(|problem| panic!("{i}: {problem}"));
            a.sync(&remote).unwrap();
            assert_eq!(a.get("mine"), json!(100 + i));
        }
    }); });
}

#[test]
fn a_damaged_copy_is_made_again() {
    let folder = folder("damaged");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("size", json!(0)); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    let copy = b.folder.join("repository");
    let damages: [fn(&Path); 5] = [
        |copy| std::fs::write(copy.join("refs/remote"), "nonsense").unwrap(),
        |copy| std::fs::write(copy.join("refs/remote.lock"), "").unwrap(),
        |copy| std::fs::write(copy.join("config"), "[nonsense").unwrap(),
        |copy| std::fs::write(copy.join("HEAD"), "").unwrap(),
        |copy| std::fs::remove_dir_all(copy.join("objects")).unwrap(),
    ];
    for (i, damage) in damages.into_iter().enumerate() {
        a.set("size", json!(i + 1)); a.sync(&remote).unwrap();
        b.set("mine", json!(i));
        damage(&copy);
        b.sync(&remote).unwrap_or_else(|problem| panic!("{i}: {problem}"));
        a.sync(&remote).unwrap();
        assert_eq!((b.get("size"), a.get("mine")), (json!(i + 1), json!(i)));
        assert!(!copy.with_extension("new").exists());
    }
    // A problem on the server isn't one here.
    std::fs::write(copy.join("kept"), "").unwrap();
    disconnect(&folder, true);
    assert!(b.sync(&remote).is_err());
    assert!(copy.join("kept").exists());
}
