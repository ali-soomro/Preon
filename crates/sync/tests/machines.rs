use editor_sync::*;
use serde_json::{Value, json};
use std::{collections::BTreeSet, path::{Path, PathBuf}, process::Command, sync::{Arc, Mutex}};

struct Rng(u64);
impl Rng {
    fn below(&mut self, n: usize) -> usize {
        self.0 ^= self.0 << 13; self.0 ^= self.0 >> 7; self.0 ^= self.0 << 17;
        (self.0 % n as u64) as usize
    }
}

fn folder(name: &str) -> PathBuf {
    let folder = std::env::temp_dir().join(format!("editor-sync-{}-{name}", std::process::id()));
    let _ = std::fs::remove_dir_all(&folder);
    std::fs::create_dir_all(&folder).unwrap();
    folder
}
fn git(folder: &Path, args: &[&str]) -> String {
    let output = Command::new("git").current_dir(folder).args(["-c", "user.name=x", "-c", "user.email=x", "-c", "commit.gpgsign=false"]).args(args).output().unwrap();
    assert!(output.status.success(), "{args:?}: {}", String::from_utf8_lossy(&output.stderr));
    String::from_utf8(output.stdout).unwrap()
}
fn server(folder: &Path) -> Remote {
    git(folder, &["init", "--quiet", "--bare", "server"]);
    Remote::new(folder.join("server").to_str().unwrap(), None, std::env::var_os("PATH").unwrap()).unwrap()
}

type During = Box<dyn FnMut(&mut Values) + Send>;

struct Machine {
    sync: Sync,
    values: Values,
    missing: Vec<Unknown>,
    broken: bool,
    /// Settings this machine's version doesn't know.
    unknown: BTreeSet<String>,
    /// Something you do while a sync is running.
    during: Option<During>,
    /// Applying stops with an error after this many changes.
    fails_after: Option<usize>,
}

impl Machine {
    fn new(folder: &Path, name: &str) -> Self {
        Machine { sync: Sync::new(folder.join(name), name), values: Values::new(), missing: vec![], broken: false, unknown: BTreeSet::new(), during: None, fails_after: None }
    }
    fn set(&mut self, key: &str, value: Value) { self.values.insert(key.into(), value); }
    fn sync(&mut self, remote: &Remote) -> Result<Report, Error> {
        let sync = Sync::new(std::mem::replace(&mut self.sync, Sync::new("", "")).folder_for_tests(), "test machine");
        let result = sync.run(remote, self, &|| true);
        self.sync = sync;
        result
    }
}

impl Store for Machine {
    fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> {
        if self.broken { return Err(Error("broken".into())); }
        let now = self.values.clone();
        if let Some(mut during) = self.during.take() { during(&mut self.values); }
        Ok((now, self.missing.clone()))
    }
    fn apply(&mut self, changes: &Values, before: &Values, _: &dyn Fn(&str) -> bool) -> Result<(), Error> {
        for (i, (key, value)) in changes.iter().enumerate() {
            if self.fails_after == Some(i) { return Err(Error("disk full".into())); }
            if self.unknown.contains(key) || self.values.get(key) != before.get(key) { continue; }
            if value.is_null() { self.values.remove(key); } else { self.values.insert(key.clone(), value.clone()); }
        }
        self.missing.clear();
        Ok(())
    }
}

#[test]
fn a_second_machine_gets_everything() {
    let folder = folder("join");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("font", json!(14)); a.set("theme", json!("dark"));
    assert_eq!(a.sync(&remote).unwrap(), Report { sent: 2, received: 0 });
    b.set("font", json!(20)); b.set("only b", json!(true));
    assert_eq!(b.sync(&remote).unwrap(), Report { sent: 1, received: 2 }, "what's shared wins when joining");
    a.sync(&remote).unwrap();
    assert_eq!(a.values, b.values);
    assert_eq!(a.values["font"], 14);
    assert_eq!(a.sync(&remote).unwrap(), Report::default(), "nothing left to do");
    let commits = git(&folder.join("server"), &["rev-list", "--count", "main"]);
    assert_eq!(commits.trim(), "2", "no commits without changes");
    // Removing a setting removes it everywhere, and it stays removed.
    b.values.remove("theme");
    b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
    assert!(!a.values.contains_key("theme") && !b.values.contains_key("theme"));
}

#[test]
fn mistakes_and_missing_files_delete_nothing() {
    let folder = folder("mistakes");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("keys/x", json!(1)); a.set("settings/y", json!(2));
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    b.broken = true;
    assert!(b.sync(&remote).is_err());
    b.broken = false;
    // The whole keys file is gone: it comes back, but a removed setting stays removed.
    b.values.clear(); b.missing = vec![Unknown::Part("keys/".into())];
    b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
    assert_eq!((b.values.get("keys/x"), b.values.get("settings/y")), (Some(&json!(1)), None));
    assert_eq!(a.values, b.values);
    // Losing the sync state means joining again, which deletes nothing either.
    std::fs::remove_file(folder.join("b/state.json")).unwrap();
    b.values.clear();
    b.sync(&remote).unwrap();
    assert_eq!(a.values, b.values);
}

#[test]
fn unknown_settings_and_edits_during_a_sync_are_kept() {
    let folder = folder("during");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    b.unknown.insert("future".into());
    a.set("future", json!(1)); a.set("font", json!(1));
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
    assert_eq!(a.values["future"], 1, "an older version must not remove what it doesn't know");
    a.set("font", json!(2)); a.sync(&remote).unwrap();
    b.during = Some(Box::new(|values| { values.insert("font".into(), json!(3)); values.insert("new".into(), json!(4)); }));
    b.sync(&remote).unwrap();
    assert_eq!((&b.values["font"], &b.values["new"]), (&json!(3), &json!(4)));
    b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
    assert_eq!((&a.values["font"], &a.values["new"]), (&json!(3), &json!(4)));
}

#[test]
fn other_repositories_are_left_alone() {
    let folder = folder("other");
    let remote = server(&folder);
    git(&folder, &["clone", "--quiet", "server", "work"]);
    std::fs::write(folder.join("work/code.txt"), "x").unwrap();
    let work = folder.join("work");
    git(&work, &["add", "."]); git(&work, &["commit", "--quiet", "-m", "x"]); git(&work, &["push", "--quiet", "origin", "HEAD:main"]);
    let before = git(&folder.join("server"), &["rev-parse", "main"]);
    let mut a = Machine::new(&folder, "a");
    a.set("x", json!(1));
    assert!(a.sync(&remote).unwrap_err().0.contains("other things"));
    assert_eq!(git(&folder.join("server"), &["rev-parse", "main"]), before);
    let missing = Remote::new(folder.join("nowhere").to_str().unwrap(), None, std::env::var_os("PATH").unwrap()).unwrap();
    assert!(a.sync(&missing).unwrap_err().0.contains("doesn't exist"));
    // Changing to another repository starts over there, without deleting anything.
    std::fs::create_dir(folder.join("second")).unwrap();
    let second = server(&folder.join("second"));
    a.sync(&second).unwrap();
    assert_eq!(a.values["x"], 1);
}

#[test]
fn machines_syncing_at_the_same_moment_all_succeed() {
    let folder = folder("same");
    let remote = Arc::new(server(&folder));
    let machines: Vec<_> = (0..4).map(|i| {
        let mut machine = Machine::new(&folder, &format!("m{i}"));
        machine.set(&format!("from {i}"), json!(i));
        Arc::new(Mutex::new(machine))
    }).collect();
    for _ in 0..3 {
        std::thread::scope(|scope| for machine in &machines {
            let remote = remote.clone();
            scope.spawn(move || { let mut machine = machine.lock().unwrap(); for _ in 0..10 { if machine.sync(&remote).is_ok() { return } } panic!("never synced") });
        });
    }
    for machine in &machines { assert_eq!(machine.lock().unwrap().values.len(), 4); }
}

fn random_use(seed: u64) {
    {
        let folder = folder(&format!("random{seed}"));
        let remote = server(&folder);
        let mut rng = Rng(seed.wrapping_mul(0x9E37_79B9_7F4A_7C15));
        let mut machines: Vec<_> = (0..3).map(|i| Machine::new(&folder, &format!("m{i}"))).collect();
        // The last change to each setting, by anyone who was up to date with it.
        let mut expected = Values::new();
        for step in 0..25 {
            let i = rng.below(3);
            machines[i].sync(&remote).unwrap();
            for _ in 0..rng.below(3) {
                let key = format!("k{}", rng.below(5));
                if rng.below(4) == 0 { machines[i].values.remove(&key); expected.remove(&key); }
                else { machines[i].set(&key, json!(step)); expected.insert(key, json!(step)); }
            }
            machines[i].sync(&remote).unwrap();
        }
        for machine in &mut machines { machine.sync(&remote).unwrap(); }
        for machine in &machines { assert_eq!(machine.values, expected, "seed {seed}"); }
    }
}

#[test]
fn random_use_ends_the_same_1() { random_use(1) }
#[test]
fn random_use_ends_the_same_2() { random_use(2) }
#[test]
fn random_use_ends_the_same_3() { random_use(3) }

#[test]
fn an_interrupted_sync_never_overrides_newer_changes() {
    for joining in [false, true] {
        let folder = folder(&format!("interrupted-{joining}"));
        let remote = server(&folder);
        let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
        for key in ["a font", "b keys", "c old"] { b.set(key, json!(14)); }
        b.sync(&remote).unwrap();
        if !joining { a.sync(&remote).unwrap(); }
        a.set("mine", json!(1));
        b.set("a font", json!(20)); b.set("b keys", json!(20)); b.values.remove("c old");
        b.sync(&remote).unwrap();
        a.fails_after = Some(1);
        assert!(a.sync(&remote).is_err());
        assert_eq!(a.values["a font"], 20);
        // Twice, with something newer arriving each time.
        b.set("a font", json!(22)); b.sync(&remote).unwrap();
        assert!(a.sync(&remote).is_err());
        b.set("a font", json!(24)); b.sync(&remote).unwrap();
        a.fails_after = None;
        a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
        assert_eq!((&a.values["a font"], &a.values["b keys"], a.values.get("c old")), (&json!(24), &json!(20), None));
        assert_eq!(a.values, b.values);
        assert_eq!(b.values["mine"], 1);
    }
}

#[test]
fn turning_it_off_stops_it_before_anything_is_sent() {
    let folder = folder("off");
    let remote = server(&folder);
    let mut a = Machine::new(&folder, "a");
    a.set("x", json!(1));
    let calls = std::cell::Cell::new(0);
    // Allowed at the start, but no longer when it's about to send.
    let result = Sync::new(folder.join("a"), "a").run(&remote, &mut a, &|| { calls.set(calls.get() + 1); calls.get() == 1 });
    assert_eq!(result.unwrap_err().0, TURNED_OFF);
    assert_eq!(git(&folder.join("server"), &["for-each-ref"]), "");
}

#[test]
fn too_much_data_is_refused_before_it_breaks_anything() {
    let folder = folder("big");
    let remote = server(&folder);
    let mut a = Machine::new(&folder, "a");
    a.set("x", json!(1)); a.sync(&remote).unwrap();
    a.set("big", json!("x".repeat(6_000_000)));
    assert!(a.sync(&remote).unwrap_err().0.contains("too big"));
    a.values.remove("big"); a.set("x", json!(2));
    // Also that it's gone, because it was noticed and could have been sent.
    assert_eq!(a.sync(&remote).unwrap().sent, 2);
}

#[test]
fn a_push_whose_answer_got_lost_doesnt_come_back_later() {
    let folder = folder("lost");
    let remote = server(&folder);
    let (mut a, mut b) = (Machine::new(&folder, "a"), Machine::new(&folder, "b"));
    a.set("font", json!(14)); a.set("old", json!(1));
    a.sync(&remote).unwrap(); b.sync(&remote).unwrap(); a.sync(&remote).unwrap();
    // The server takes the change, and then the connection breaks.
    let hook = folder.join("server/hooks/post-receive");
    std::fs::create_dir_all(hook.parent().unwrap()).unwrap();
    std::fs::write(&hook, "#!/bin/sh\nkill -9 $PPID\n").unwrap();
    use std::os::unix::fs::PermissionsExt;
    std::fs::set_permissions(&hook, std::fs::Permissions::from_mode(0o755)).unwrap();
    a.set("font", json!(20)); a.values.remove("old");
    assert!(a.sync(&remote).is_err());
    std::fs::remove_file(&hook).unwrap();
    b.sync(&remote).unwrap();
    assert_eq!((&b.values["font"], b.values.get("old")), (&json!(20), None), "it did arrive");
    b.set("font", json!(22)); b.set("old", json!(2));
    b.sync(&remote).unwrap(); a.sync(&remote).unwrap(); b.sync(&remote).unwrap();
    assert_eq!((&a.values["font"], &a.values["old"]), (&json!(22), &json!(2)));
    assert_eq!(a.values, b.values);
}

#[test]
fn turning_it_off_ends_a_slow_connection() {
    let folder = folder("slow");
    let remote = server(&folder);
    let hook = folder.join("server/hooks/pre-receive");
    std::fs::create_dir_all(hook.parent().unwrap()).unwrap();
    std::fs::write(&hook, "#!/bin/sh\nsleep 30\n").unwrap();
    use std::os::unix::fs::PermissionsExt;
    std::fs::set_permissions(&hook, std::fs::Permissions::from_mode(0o755)).unwrap();
    let mut a = Machine::new(&folder, "a");
    a.set("x", json!(1));
    let started = std::time::Instant::now();
    let result = Sync::new(folder.join("a"), "a").run(&remote, &mut a, &|| started.elapsed().as_millis() < 1500);
    assert_eq!(result.unwrap_err().0, TURNED_OFF);
    assert!(started.elapsed().as_secs() < 10);
}
