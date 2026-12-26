//! Keeps settings the same on several machines through a Git repository.
//!
//! Every setting is synced on its own, and the latest change to it wins. Each machine only
//! ever writes its own file in the repository, so machines can't cause conflicts in Git.

mod git;
pub mod github;

pub use git::Remote;
use serde_json::{Map, Value, json};
use std::{
    collections::{BTreeMap, BTreeSet},
    fmt, fs,
    io::Write,
    path::{Path, PathBuf},
    time::{SystemTime, UNIX_EPOCH},
};

/// Settings by name, such as `settings/font_size`.
pub type Values = BTreeMap<String, Value>;

#[derive(Debug)]
pub struct Error(pub String);

impl fmt::Display for Error {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.0)
    }
}
impl std::error::Error for Error {}
pub(crate) fn error<T>(message: impl Into<String>) -> Result<T, Error> {
    Err(Error(message.into()))
}

/// When a change was made. Later than every change its machine knew about, even if that
/// machine's clock is slow.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, PartialOrd, Ord)]
struct Time {
    millis: u64,
    count: u64,
}

#[derive(Clone, Debug, PartialEq)]
struct Record {
    /// `Null` if the setting was removed. That must be remembered, or an older value from
    /// another machine would bring it back.
    value: Value,
    time: Time,
}

type Records = BTreeMap<String, Record>;

impl Time {
    /// Times are far below this for thousands of years. Anything above it isn't real.
    const END: u64 = 1 << 47;

    fn is_real(self) -> bool {
        self.millis < Time::END && self.count < Time::END
    }

    fn after(self, now: u64) -> Result<Time, Error> {
        let next = if now > self.millis {
            Time { millis: now, count: 0 }
        } else if self.count + 1 < Time::END {
            Time { count: self.count + 1, ..self }
        } else {
            Time { millis: self.millis + 1, count: 0 }
        };
        if next.is_real() { Ok(next) } else { error("a synced file has an impossible date") }
    }
}

const FORMAT: u64 = 1;
/// The error when `allowed` returned false.
pub const TURNED_OFF: &str = "sync was turned off";

fn write_records(machine_name: &str, records: &Records) -> String {
    let file = json!({ "format": FORMAT, "machine": machine_name, "changes": changes_to_json(records) });
    serde_json::to_string_pretty(&file).unwrap() + "\n"
}

fn changes_to_json(records: &Records) -> Map<String, Value> {
    let one = |record: &Record| json!({ "value": record.value, "time": [record.time.millis, record.time.count] });
    records.iter().map(|(key, record)| (key.clone(), one(record))).collect()
}

fn read_records(text: &str) -> Result<Records, Error> {
    let Ok(file) = serde_json::from_str::<Value>(text) else { return error("a synced file is damaged") };
    match file["format"].as_u64() {
        Some(FORMAT) => {}
        Some(newer) if newer > FORMAT => return error("another machine uses a newer version of this editor. Update this one first"),
        _ => return error("a synced file is damaged"),
    }
    changes_from_json(&file["changes"])
}

fn changes_from_json(changes: &Value) -> Result<Records, Error> {
    let Some(changes) = changes.as_object() else { return error("a synced file is damaged") };
    changes
        .iter()
        .map(|(key, change)| {
            let time = change["time"][0].as_u64().zip(change["time"][1].as_u64());
            match (change.get("value"), time) {
                (Some(value), Some((millis, count))) if (Time { millis, count }).is_real() => {
                    Ok((key.clone(), Record { value: value.clone(), time: Time { millis, count } }))
                }
                _ => error("a synced file is damaged"),
            }
        })
        .collect()
}

/// The latest change to each setting. Every machine gets the same answer, in any order.
fn merge<'a>(machines: impl Iterator<Item = (&'a String, &'a Records)>) -> Records {
    let mut latest: BTreeMap<String, (&String, &Record)> = BTreeMap::new();
    for (machine, records) in machines {
        for (key, record) in records {
            match latest.get(key) {
                Some((other, best)) if (best.time, *other) >= (record.time, machine) => {}
                _ => {
                    latest.insert(key.clone(), (machine, record));
                }
            }
        }
    }
    latest.into_iter().map(|(key, (_, record))| (key, record.clone())).collect()
}

/// What this machine remembers between syncs.
#[derive(Clone, Debug, Default, PartialEq)]
struct Memory {
    machine: String,
    remote: String,
    /// The settings when they were last in step. A difference from this is a change you made.
    seen: Values,
    /// Whether this machine has ever synced with `remote`.
    joined: bool,
    /// Values from other machines that were being put in place. If that was interrupted, this
    /// tells them apart from changes you made.
    arriving: Values,
    /// Changes that were being sent. If the answer got lost, this machine's file in the
    /// repository shows whether they arrived.
    leaving: Records,
}

impl Memory {
    fn read(path: &Path) -> Result<Memory, Error> {
        let text = match fs::read_to_string(path) {
            Err(problem) if problem.kind() == std::io::ErrorKind::NotFound => return Ok(Memory::default()),
            text => text.map_err(|problem| Error(format!("couldn't read the sync state: {problem}")))?,
        };
        // Without it, this machine simply joins again. Nothing is deleted by that.
        let Ok(value) = serde_json::from_str::<Value>(&text) else { return Ok(Memory::default()) };
        let values = |name: &str| value[name].as_object().into_iter().flatten().map(|(k, v)| (k.clone(), v.clone())).collect();
        Ok(Memory {
            machine: value["machine"].as_str().unwrap_or("").to_string(),
            remote: value["remote"].as_str().unwrap_or("").to_string(),
            seen: values("seen"),
            arriving: values("arriving"),
            leaving: changes_from_json(&value["leaving"]).unwrap_or_default(),
            joined: value["joined"].as_bool().unwrap_or(false),
        })
    }

    fn write(&self, path: &Path) -> Result<(), Error> {
        let value = json!({
            "machine": self.machine, "remote": self.remote, "joined": self.joined,
            "seen": self.seen, "arriving": self.arriving, "leaving": changes_to_json(&self.leaving),
        });
        write_safely(path, &value.to_string()).map_err(|problem| Error(format!("couldn't save the sync state: {problem}")))
    }
}

fn write_safely(path: &Path, text: &str) -> std::io::Result<()> {
    let temporary = path.with_extension(format!("{}.tmp", std::process::id()));
    let mut file = fs::File::create(&temporary)?;
    file.write_all(text.as_bytes())?;
    file.sync_all()?;
    fs::rename(&temporary, path)
}

/// The settings on this machine, wherever they're kept.
pub trait Store {
    /// The current settings, and the starts of names for which there's nothing to go on,
    /// because the file that holds them is gone. Those are restored instead of removed
    /// everywhere. An error if a file can't be understood, because then a mistake in it
    /// would look like you had removed your settings.
    fn read(&mut self) -> Result<(Values, Vec<String>), Error>;

    /// Changes these settings. `Null` removes one. A setting that no longer has the value it
    /// had in `before` was changed meanwhile, and must be left alone. So must anything this
    /// version of the editor doesn't understand.
    fn apply(&mut self, changes: &Values, before: &Values) -> Result<(), Error>;
}

#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct Report {
    /// How many settings went out and came in.
    pub sent: usize,
    pub received: usize,
}

pub struct Sync {
    folder: PathBuf,
    machine_name: String,
}

impl Sync {
    /// `folder` is where this machine keeps its copy of the repository.
    pub fn new(folder: impl Into<PathBuf>, machine_name: impl Into<String>) -> Self {
        Sync { folder: folder.into(), machine_name: machine_name.into() }
    }

    #[doc(hidden)]
    pub fn folder_for_tests(&self) -> PathBuf {
        self.folder.clone()
    }

    fn memory_file(&self) -> PathBuf {
        self.folder.join("state.json")
    }

    /// Gets everyone's changes, sends this machine's, and applies the result to `store`.
    /// Can take a while. Only one may run at a time for a folder. Nothing is sent or changed
    /// any more once `allowed` returns false.
    pub fn run(&self, remote: &Remote, store: &mut dyn Store, allowed: &dyn Fn() -> bool) -> Result<Report, Error> {
        let check = || if allowed() { Ok(()) } else { Err(Error(TURNED_OFF.into())) };
        fs::create_dir_all(&self.folder).map_err(|problem| Error(format!("couldn't create the sync folder: {problem}")))?;
        let _only = Lock::take(&self.folder)?;
        check()?;
        let mut memory = Memory::read(&self.memory_file())?;
        if memory.machine.is_empty() {
            memory.machine = new_machine();
        }
        if memory.remote != remote.address() {
            // A different repository knows nothing about what was seen in the last one.
            memory = Memory { machine: memory.machine, remote: remote.address().to_string(), ..Memory::default() };
        }
        // Saved before anything is sent, so this machine never writes under two names.
        memory.write(&self.memory_file())?;

        let repository = git::Repository::open(&self.folder.join("repository"), remote, allowed)?;
        let (local, missing) = store.read()?;
        // What an interrupted sync did put in place counts as seen.
        for (key, value) in std::mem::take(&mut memory.arriving) {
            if local.get(&key).unwrap_or(&Value::Null) == &value {
                match value {
                    Value::Null => drop(memory.seen.remove(&key)),
                    value => drop(memory.seen.insert(key, value)),
                }
            }
        }
        let mut tries = 0;
        let (latest, sent) = loop {
            let base = repository.fetch()?;
            let mut machines = BTreeMap::new();
            for (machine, text) in &base.files {
                machines.insert(machine.clone(), read_records(text)?);
            }
            let before = merge(machines.iter());
            // What did arrive last time isn't a new change, even if nobody said that it had.
            for (key, record) in std::mem::take(&mut memory.leaving) {
                if memory.joined && machines.get(&memory.machine).and_then(|mine| mine.get(&key)) == Some(&record) {
                    match record.value {
                        Value::Null => drop(memory.seen.remove(&key)),
                        value => drop(memory.seen.insert(key, value)),
                    }
                }
            }
            let changes = self.changes(&memory, &local, &missing, &before)?;
            if changes.is_empty() && base.is_ready() {
                break (before, 0);
            }
            let sent = changes.len();
            machines.entry(memory.machine.clone()).or_default().extend(changes.clone());
            let text = write_records(&self.machine_name, &machines[&memory.machine]);
            if text.len() > git::MAX_FILE {
                return error("your themes are too big to sync. Remove some, or make them smaller");
            }
            // Never send something that no machine could read.
            read_records(&text)?;
            check()?;
            memory.leaving = changes;
            memory.write(&self.memory_file())?;
            if repository.push(&base, &memory.machine, &text, &format!("Changes from {}", self.machine_name))? {
                break (merge(machines.iter()), sent);
            }
            // Another machine was faster. Look at its changes and try again.
            tries += 1;
            if tries == 5 {
                return error("other machines are syncing right now. It'll be tried again soon");
            }
            std::thread::sleep(std::time::Duration::from_millis(100 << tries));
        };

        let wanted: Values = latest.into_iter().map(|(key, record)| (key, record.value)).collect();
        let incoming: Values = wanted
            .iter()
            .filter(|(key, value)| local.get(*key).unwrap_or(&Value::Null) != *value)
            .map(|(key, value)| (key.clone(), value.clone()))
            .collect();
        if !incoming.is_empty() {
            check()?;
            memory.arriving = incoming.clone();
            // Until this has worked, the sync isn't finished, and this machine may have joined
            // for the first time. What it knows now is what it had.
            if !memory.joined {
                memory.seen = local.clone();
                memory.joined = true;
            }
            memory.write(&self.memory_file())?;
            store.apply(&incoming, &local)?;
        }
        let after = if incoming.is_empty() { local.clone() } else { store.read()?.0 };
        let mut report = Report { sent, received: 0 };
        let keys: BTreeSet<&String> = local.keys().chain(after.keys()).chain(wanted.keys()).collect();
        let mut seen = Values::new();
        for key in keys {
            let (now, then) = (after.get(key), local.get(key));
            report.received += (now != then && now == wanted.get(key).filter(|value| !value.is_null())) as usize;
            // If it changed while this was running, remember the old value, so that the next
            // sync notices. If it couldn't be applied, that isn't a change you made.
            let known = if now == wanted.get(key).filter(|value| !value.is_null()) || now == then { now } else { then };
            if let Some(value) = known {
                seen.insert(key.clone(), value.clone());
            }
        }
        memory.seen = seen;
        memory.arriving.clear();
        memory.leaving.clear();
        memory.joined = true;
        memory.write(&self.memory_file())?;
        Ok(report)
    }

    /// The changes made on this machine since the last sync.
    fn changes(&self, memory: &Memory, local: &Values, missing: &[String], latest: &Records) -> Result<Records, Error> {
        let highest = latest.values().map(|record| record.time).max().unwrap_or_default();
        let now = SystemTime::now().duration_since(UNIX_EPOCH).map_or(0, |time| time.as_millis() as u64);
        let keys: BTreeSet<&String> = local.keys().chain(memory.seen.keys()).collect();
        let changes: Values = keys
            .into_iter()
            .filter_map(|key| {
                let value = local.get(key).cloned().unwrap_or(Value::Null);
                let known = latest.get(key);
                // Already the latest everywhere, perhaps because the last sync was interrupted.
                if known.map_or(&Value::Null, |record| &record.value) == &value {
                    return None;
                }
                let changed = if memory.joined {
                    memory.seen.get(key) != local.get(key)
                } else {
                    // When joining, what's already shared wins, and the rest is added to it.
                    known.is_none()
                };
                let lost = value.is_null() && missing.iter().any(|start| key.starts_with(start.as_str()));
                (changed && !lost).then(|| (key.clone(), value))
            })
            .collect();
        if changes.is_empty() {
            return Ok(Records::new());
        }
        let time = highest.after(now)?;
        Ok(changes.into_iter().map(|(key, value)| (key, Record { value, time })).collect())
    }
}

/// A name for this machine that no other will have. It says nothing about you.
fn new_machine() -> String {
    use std::hash::{BuildHasher, Hasher};
    let random = || std::collections::hash_map::RandomState::new().build_hasher().finish();
    format!("{:016x}", random() ^ random().rotate_left(32) ^ SystemTime::now().duration_since(UNIX_EPOCH).map_or(0, |t| t.as_nanos() as u64))
}

/// Keeps two editors on one machine from syncing at once. The system releases it if the
/// editor crashes.
struct Lock(fs::File);

impl Drop for Lock {
    fn drop(&mut self) {
        // Just closing the file isn't enough: a process that's starting at this moment can
        // still have a copy of it.
        let _ = self.0.unlock();
    }
}

impl Lock {
    fn take(folder: &Path) -> Result<Lock, Error> {
        let file = fs::File::create(folder.join("lock")).map_err(|problem| Error(format!("couldn't lock the sync folder: {problem}")))?;
        match file.try_lock() {
            Ok(()) => Ok(Lock(file)),
            Err(_) => error("another window is syncing right now"),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn records(items: &[(&str, Value, u64)]) -> Records {
        items.iter().map(|(key, value, millis)| (key.to_string(), Record { value: value.clone(), time: Time { millis: *millis, count: 0 } })).collect()
    }

    #[test]
    fn the_latest_change_wins_in_any_order() {
        let a = ("a".to_string(), records(&[("x", json!(1), 5), ("y", json!(1), 9), ("tie", json!("a"), 7)]));
        let b = ("b".to_string(), records(&[("x", json!(2), 6), ("y", Value::Null, 8), ("tie", json!("b"), 7)]));
        let one = merge([(&a.0, &a.1), (&b.0, &b.1)].into_iter());
        let two = merge([(&b.0, &b.1), (&a.0, &a.1)].into_iter());
        assert_eq!(one, two);
        assert_eq!((&one["x"].value, &one["y"].value, &one["tie"].value), (&json!(2), &json!(1), &json!("b")));
    }

    #[test]
    fn there_is_always_a_later_time() {
        let last = Time::END - 1;
        for (time, now) in [((5, 0), 9), ((9, 3), 5), ((5, last), 1), ((last, 0), 1)] {
            let time = Time { millis: time.0, count: time.1 };
            let next = time.after(now).unwrap();
            assert!(next > time && next.is_real());
        }
        assert!(Time { millis: last, count: last }.after(1).is_err());
        assert!(Time::default().after(u64::MAX).is_err());
    }

    #[test]
    fn files_survive_a_round_trip_and_damage_is_noticed() {
        let all = records(&[("keys/漢/\"x\"", json!({ "a": [1, null] }), 5), ("gone", Value::Null, 6)]);
        assert_eq!(read_records(&write_records("My Mac", &all)).unwrap(), all);
        for bad in ["", "{}", "[1]", r#"{"format":1}"#, r#"{"format":1,"changes":{"a":{"value":1}}}"#,
            r#"{"format":1,"changes":{"a":{"value":1,"time":[18446744073709551615,18446744073709551615]}}}"#] {
            assert!(read_records(bad).is_err(), "{bad}");
        }
        assert!(read_records(r#"{"format":2,"changes":{}}"#).unwrap_err().0.contains("newer version"));
    }
}
