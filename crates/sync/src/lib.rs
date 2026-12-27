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
    sync::{Mutex, atomic::{AtomicU64, Ordering}},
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
            // After a time from a clock that was ahead. Others can also make a change after that,
            // so the count says when this one was made.
            Time { count: (self.count + 1).max(now), ..self }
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
    /// The times of the changes in `arriving`.
    arriving_times: Times,
    /// Your changes that aren't known to have arrived, each with the time it was made. The time
    /// never changes again, so sending one twice does no harm.
    pending: Records,
    /// The last change to each setting that was looked at, as in the journal. If it's another one
    /// now, you've changed it again, perhaps back to what it was.
    handled: Times,
    /// Which journal that was. A new one says nothing about that.
    journal: String,
    /// The time of the first change to each that may have been sent to `remote`, because the
    /// answer can get lost. Forgotten once this machine has seen it removed.
    tried: Times,
    /// The time of the change behind each value you've seen, also for removed settings.
    times: Times,
    /// Written by a version that didn't remember times yet, and not synced since.
    old: bool,
}

type Times = BTreeMap<String, Time>;

/// When you last changed each setting. What a sync changes doesn't count. It has a file of its
/// own, so that a change can be written down at once, also while a sync is waiting for the network.
struct Journal {
    /// Another one if the file was lost or damaged.
    id: String,
    values: Values,
    /// The time of each, and how many there have been. A clock that's set back can't change that.
    /// None means that it was only found when this journal was new, so it may be from any time.
    times: Times,
    /// When this machine last looked at its settings. A change found later was made after that.
    looked: u64,
}

/// What a look at the settings has found.
struct Look {
    local: Values,
    unknown: Vec<Unknown>,
    /// When you last changed each, if that's known.
    changed: Times,
    journal: String,
}

/// A change of yours that isn't in a journal yet.
struct Note {
    id: u64,
    /// Where the journal is.
    folder: PathBuf,
    key: String,
    value: Value,
    time: u64,
    /// Whether it's in the file by now.
    made: bool,
}

static NOTES: Mutex<Vec<Note>> = Mutex::new(vec![]);

/// A change that you're about to make. Forgotten again unless it's `made`.
pub struct Change(u64);

impl Change {
    pub fn made(self) {
        NOTES.lock().unwrap().iter_mut().filter(|note| note.id == self.0).for_each(|note| note.made = true);
    }
}

impl Drop for Change {
    fn drop(&mut self) {
        NOTES.lock().unwrap().retain(|note| note.id != self.0 || note.made);
    }
}

impl Journal {
    /// A note says all there is to know about its change.
    fn record(&mut self, key: &str, value: &Value, time: u64) {
        let count = self.times.get(key).map_or(1, |last| last.count + 1);
        self.times.insert(key.to_string(), Time { millis: time, count });
        match value {
            Value::Null => drop(self.values.remove(key)),
            value => drop(self.values.insert(key.to_string(), value.clone())),
        }
    }

    fn write(&self, path: &Path) -> Result<(), Error> {
        let text = json!({ "id": self.id, "values": self.values, "times": times_to_json(&self.times), "looked": self.looked }).to_string();
        write_safely(path, &text).map_err(|problem| Error(format!("couldn't save the sync state: {problem}")))
    }

    fn read(path: &Path) -> Journal {
        // Without it, the files still say roughly when something changed.
        let value: Value = fs::read_to_string(path).ok().and_then(|text| serde_json::from_str(&text).ok()).unwrap_or_default();
        Journal {
            id: value["id"].as_str().map_or_else(new_id, str::to_string),
            values: value["values"].as_object().into_iter().flatten().map(|(key, value)| (key.clone(), value.clone())).collect(),
            times: times_from_json(&value["times"]),
            looked: value["looked"].as_u64().unwrap_or(0),
        }
    }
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
            arriving_times: times_from_json(&value["arriving_times"]),
            // Versions before this one called it `leaving`.
            pending: changes_from_json(&value["pending"]).or_else(|_| changes_from_json(&value["leaving"])).unwrap_or_default(),
            handled: times_from_json(&value["handled"]),
            journal: value["journal"].as_str().unwrap_or("").to_string(),
            tried: times_from_json(&value["tried"]),
            times: times_from_json(&value["times"]),
            old: value["old"].as_bool().unwrap_or(value.get("pending").is_none()),
            joined: value["joined"].as_bool().unwrap_or(false),
        })
    }

    /// Of what a sync was putting in place, what did get there counts as seen. The rest is forgotten.
    fn settle(&mut self, local: &Values) {
        let mut times = std::mem::take(&mut self.arriving_times);
        for (key, value) in std::mem::take(&mut self.arriving) {
            if local.get(&key).unwrap_or(&Value::Null) == &value {
                self.pending.remove(&key);
                if let Some(time) = times.remove(&key) {
                    self.times.insert(key.clone(), time);
                }
                match value {
                    Value::Null => {
                        self.seen.remove(&key);
                        self.tried.remove(&key);
                    }
                    value => drop(self.seen.insert(key, value)),
                }
            }
        }
    }

    fn write(&self, path: &Path) -> Result<(), Error> {
        let value = json!({
            "machine": self.machine, "remote": self.remote, "joined": self.joined,
            "seen": self.seen, "arriving": self.arriving, "pending": changes_to_json(&self.pending),
            "arriving_times": times_to_json(&self.arriving_times), "times": times_to_json(&self.times),
            "handled": times_to_json(&self.handled), "journal": self.journal, "tried": times_to_json(&self.tried), "old": self.old,
        });
        write_safely(path, &value.to_string()).map_err(|problem| Error(format!("couldn't save the sync state: {problem}")))
    }
}

fn times_to_json(times: &Times) -> Value {
    times.iter().map(|(key, time)| (key.clone(), json!([time.millis, time.count]))).collect::<Map<_, _>>().into()
}

fn times_from_json(value: &Value) -> Times {
    let one = |value: &Value| Some(Time { millis: value[0].as_u64()?, count: value[1].as_u64()? }).filter(|time| time.is_real());
    value.as_object().into_iter().flatten().filter_map(|(key, value)| Some((key.clone(), one(value)?))).collect()
}

/// Whether the whole file or folder with this setting is gone, which isn't the same as removing it.
/// Settings that nothing is known about.
#[derive(Clone, Debug, PartialEq)]
pub enum Unknown {
    One(String),
    /// All with names that start with this.
    Part(String),
}

fn is_unknown(key: &str, unknown: &[Unknown]) -> bool {
    unknown.iter().any(|unknown| match unknown {
        Unknown::One(name) => key == name,
        Unknown::Part(start) => key.starts_with(start.as_str()),
    })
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
    /// The current settings, and those for which there's nothing to go on, because the file that
    /// holds them is gone. Those are restored instead of removed everywhere. An error if a file
    /// can't be understood, because then a mistake in it would look like you had removed your
    /// settings.
    fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error>;

    /// After an error from `read`: what can be understood, and all the rest. That way, a mistake
    /// doesn't keep your other changes from being written down.
    fn read_partly(&mut self) -> (Values, Vec<Unknown>) {
        (Values::new(), vec![Unknown::Part(String::new())])
    }

    /// When the file that holds this setting was last changed, if that's known.
    fn changed_at(&self, _name: &str) -> Option<SystemTime> {
        None
    }

    /// Whether this is something you've made, such as a theme, and not only a choice. Then it's
    /// never replaced by something else that happens to have the same name.
    fn is_work(&self, _name: &str) -> bool {
        false
    }

    /// This is about to be replaced because other machines have something else under the same
    /// name, and they've never had this work of yours. Keep it under a name that isn't `shared`,
    /// because all of those are replaced. It can be asked again if a sync was interrupted.
    fn keep_copy(&mut self, _name: &str, _shared: &Values) -> Result<(), Error> {
        Ok(())
    }

    /// Changes these settings. `Null` removes one. A setting that no longer has the value it
    /// had in `before` was changed meanwhile, and must be left alone. So must anything this
    /// version of the editor doesn't understand.
    ///
    /// `noted` says whether you've changed one just now, perhaps back to what it was. It has to be
    /// asked after making sure that another change can't go unnoticed.
    fn apply(&mut self, changes: &Values, before: &Values, noted: &dyn Fn(&str) -> bool) -> Result<(), Error>;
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
    clock: fn() -> u64,
}

fn millis(time: SystemTime) -> u64 {
    time.duration_since(UNIX_EPOCH).map_or(0, |time| time.as_millis() as u64)
}

impl Sync {
    /// `folder` is where this machine keeps its copy of the repository.
    pub fn new(folder: impl Into<PathBuf>, machine_name: impl Into<String>) -> Self {
        Sync { folder: folder.into(), machine_name: machine_name.into(), clock: || millis(SystemTime::now()) }
    }

    #[doc(hidden)]
    pub fn with_clock(mut self, clock: fn() -> u64) -> Self {
        self.clock = clock;
        self
    }

    /// Whether something may have been sent from here, ever.
    pub fn has_tried(&self) -> bool {
        self.memory_file().is_file()
    }

    /// Writes down what you changed, and when. Needs no connection, and can be called at any
    /// time. The more often, the better it's known when each setting was changed.
    pub fn notice(&self, store: &mut dyn Store) -> Result<(), Error> {
        self.create_folder()?;
        let turn = self.journal_turn()?;
        // What an interrupted sync did put in place isn't a change of yours.
        let arriving = Memory::read(&self.memory_file()).map(|memory| memory.arriving).unwrap_or_default();
        self.write_down(&turn, store, &arriving).map(drop)
    }

    /// Remembers that you're changing this setting at this time. It never waits, so it can be used
    /// for changes that follow each other faster than the settings can be read. The next look
    /// writes it down.
    pub fn note(&self, key: &str, value: Value, time: SystemTime) -> Change {
        static NEXT: AtomicU64 = AtomicU64::new(0);
        let id = NEXT.fetch_add(1, Ordering::Relaxed);
        NOTES.lock().unwrap().push(Note { id, folder: self.folder.clone(), key: key.to_string(), value, time: millis(time), made: false });
        Change(id)
    }

    /// Keeps the notes that aren't in the journal yet. For when the editor quits, because it doesn't
    /// wait for anything.
    pub fn keep_notes(&self) {
        let mut notes = NOTES.lock().unwrap();
        let mine: Vec<Value> = notes.iter().filter(|note| note.folder == self.folder && note.made).map(|note| json!([note.key, note.value, note.time])).collect();
        if mine.is_empty() {
            return;
        }
        let path = self.folder.join(format!("notes-{:020}-{}.json", (self.clock)(), std::process::id()));
        if write_safely(&path, &Value::from(mine).to_string()).is_ok() {
            notes.retain(|note| note.folder != self.folder || !note.made);
        }
    }

    /// Records what `keep_notes` has left behind. Returns the files, which can go once the journal
    /// is written.
    fn take_kept(&self, journal: &mut Journal) -> Vec<PathBuf> {
        let is_kept = |path: &PathBuf| {
            let name = path.file_name().unwrap_or_default().to_string_lossy().into_owned();
            name.starts_with("notes-") && name.ends_with(".json")
        };
        let mut files: Vec<PathBuf> = fs::read_dir(&self.folder).into_iter().flatten().filter_map(|entry| Some(entry.ok()?.path())).filter(is_kept).collect();
        // The oldest first.
        files.sort();
        for file in &files {
            let notes: Value = fs::read_to_string(file).ok().and_then(|text| serde_json::from_str(&text).ok()).unwrap_or_default();
            for note in notes.as_array().into_iter().flatten() {
                if let (Some(key), Some(time)) = (note[0].as_str(), note[2].as_u64()) {
                    journal.record(key, &note[1], time);
                }
            }
        }
        files
    }

    /// Whether you're changing this setting right now, or have since the last look.
    fn is_noted(&self, key: &str) -> bool {
        NOTES.lock().unwrap().iter().any(|note| note.folder == self.folder && note.key == key)
    }

    /// Only one at a time can look at the settings and write in the journal.
    fn journal_turn(&self) -> Result<Lock, Error> {
        Lock::wait(&self.folder.join("changes.lock"))
    }

    /// Those that a sync has just `applied` weren't changed by you. Even if the settings can't be
    /// read because of a mistake, everything that's clear is written down before that's reported.
    fn write_down(&self, _turn: &Lock, store: &mut dyn Store, applied: &Values) -> Result<Look, Error> {
        let path = self.folder.join("changes.json");
        let mut journal = Journal::read(&path);
        let first = journal.looked == 0;
        let kept = self.take_kept(&mut journal);
        let now = (self.clock)();
        // Your changes to each setting that have a note, in order: which one, the value, and when.
        let notes = || -> BTreeMap<String, Vec<(u64, Value, u64)>> {
            let mut found = BTreeMap::<_, Vec<_>>::new();
            for note in NOTES.lock().unwrap().iter().filter(|note| note.folder == self.folder && note.made) {
                found.entry(note.key.clone()).or_default().push((note.id, note.value.clone(), note.time));
            }
            found
        };
        let saving = |key: &str, value: Option<&Value>| {
            let notes = NOTES.lock().unwrap();
            let same = |note: &&Note| note.folder == self.folder && !note.made && note.key == key && note.value == *value.unwrap_or(&Value::Null);
            notes.iter().rev().find(same).map(|note| note.time)
        };
        let before = notes();
        let ((local, unknown), problem) = match store.read() {
            Ok(found) => (found, None),
            Err(problem) => (store.read_partly(), Some(problem)),
        };
        // Reading can take long, and find what was only just changed.
        let read_at = (self.clock)();
        let notes = notes();
        let keys: BTreeSet<String> = local.keys().chain(journal.values.keys()).chain(notes.keys()).cloned().collect();
        let mut changed = first || !kept.is_empty();
        // Up to which note of each setting this has looked.
        let mut done = BTreeMap::new();
        for key in keys {
            let value = local.get(&key);
            let mine = notes.get(&key).map_or(&[][..], Vec::as_slice);
            let old = before.get(&key).map_or(0, Vec::len);
            if value.is_none() && is_unknown(&key, &unknown) {
                // What you changed before that is over, so a file that's gone can come back.
                if let Some((id, value, time)) = mine[..old.min(mine.len())].last() {
                    journal.record(&key, value, *time);
                    done.insert(key, *id);
                    changed = true;
                }
                continue;
            }
            let differs = journal.values.get(&key) != value;
            // What was found has to be the last change from before the reading, or a later one.
            let since = &mine[old.saturating_sub(1).min(mine.len())..];
            let found = since.iter().rev().find(|(_, noted, _)| noted == value.unwrap_or(&Value::Null));
            let made = if let Some((id, _, time)) = found {
                // Also if the setting is what it was before, because then you've changed it back.
                done.insert(key.clone(), *id);
                Some(*time)
            } else if let Some(time) = saving(&key, value).filter(|_| differs) {
                // It's in the file, but the save hasn't said so yet. Its note stays until then.
                Some(time)
            } else {
                // Perhaps changed in the file, after the changes that have a note.
                let last = mine[..old.min(mine.len())].last();
                done.extend(last.map(|(id, ..)| (key.clone(), *id)));
                let theirs = applied.get(&key) == Some(value.unwrap_or(&Value::Null));
                (last.is_some() || differs && !theirs).then(|| {
                    // Not before the last look, and not in the future. The file's time can be that
                    // of something else in it, but it was before your next change to this.
                    let after = last.map_or(0, |(.., time)| *time).max(journal.looked);
                    let next = mine.get(old).map_or(read_at, |(.., time)| *time);
                    store.changed_at(&key).map_or(read_at, millis).max(after).min(next).min(read_at)
                })
            };
            if let Some(made) = made {
                let only_found = first && mine.is_empty();
                let count = journal.times.get(&key).map_or(!only_found as u64, |last| last.count + 1);
                journal.times.insert(key.clone(), Time { millis: made, count });
            }
            changed |= differs || made.is_some();
            match value {
                Some(value) => drop(journal.values.insert(key, value.clone())),
                None => drop(journal.values.remove(&key)),
            }
        }
        if problem.is_none() {
            journal.looked = now;
        }
        if let Err(unwritten) = journal.write(&path) && changed {
            // Otherwise there's nothing to lose.
            return Err(problem.unwrap_or(unwritten));
        }
        // Those are in the journal now, and not before that has worked.
        kept.iter().for_each(|file| drop(fs::remove_file(file)));
        NOTES.lock().unwrap().retain(|note| note.folder != self.folder || !note.made || done.get(&note.key).is_none_or(|id| note.id > *id));
        match problem {
            Some(problem) => Err(problem),
            None => Ok(Look { local, unknown, changed: journal.times, journal: journal.id }),
        }
    }

    fn create_folder(&self) -> Result<(), Error> {
        fs::create_dir_all(&self.folder).map_err(|problem| Error(format!("couldn't create the sync folder: {problem}")))
    }

    /// Reads the settings, and adds what's different to the changes that have to be sent.
    fn look(&self, memory: &mut Memory, store: &mut dyn Store) -> Result<(Values, Times), Error> {
        let Look { local, unknown, changed, journal } = self.write_down(&self.journal_turn()?, store, &memory.arriving)?;
        memory.settle(&local);
        let mut keys: BTreeSet<String> = memory.pending.keys().cloned().collect();
        // Before joining, nothing counts as a change yet.
        if memory.joined {
            keys.extend(local.keys().chain(memory.seen.keys()).chain(changed.keys()).cloned());
        }
        for key in keys {
            let value = local.get(&key).cloned().unwrap_or(Value::Null);
            let pending = memory.pending.get(&key);
            let before = pending.map(|record| &record.value).or(memory.seen.get(&key)).unwrap_or(&Value::Null);
            // Also if you've changed it back, because then that's your latest change.
            let again = memory.joined
                && if memory.journal == journal { changed.get(&key) != memory.handled.get(&key) } else { changed.get(&key).is_some_and(|time| time.count > 0) };
            if (*before == value && !again) || (value.is_null() && is_unknown(&key, &unknown)) {
                continue;
            }
            // Later than what you saw, whatever the clocks say.
            let known = pending.map(|record| record.time).max(memory.times.get(&key).copied()).unwrap_or_default();
            let time = known.after(self.changed_at(store, &changed, &key))?;
            memory.pending.insert(key, Record { value, time });
        }
        (memory.handled, memory.journal) = (changed.clone(), journal);
        Ok((local, changed))
    }

    fn changed_at(&self, store: &dyn Store, changed: &Times, key: &str) -> u64 {
        // The journal doesn't know what was removed before there was one, but the files do.
        let now = (self.clock)();
        changed.get(key).map_or_else(|| store.changed_at(key).map_or(now, millis).min(now), |time| time.millis)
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
        self.create_folder()?;
        let _only = Lock::take(&self.folder)?;
        check()?;
        let mut memory = Memory::read(&self.memory_file())?;
        if memory.machine.is_empty() {
            memory.machine = new_id();
        }
        if memory.remote != remote.address() {
            // A different repository knows nothing about what was seen in the last one.
            memory = Memory { machine: memory.machine, remote: remote.address().to_string(), ..Memory::default() };
        }
        let (local, changed) = self.look(&mut memory, store)?;
        // Saved before anything is sent, so this machine never writes under two names, and what
        // you changed keeps its time however long it takes to arrive.
        memory.write(&self.memory_file())?;

        let mut repository = git::Repository::open(&self.folder.join("repository"), remote, allowed)?;
        let (mut tries, mut repaired) = (0, false);
        let (latest, sent, unshared) = loop {
            let base = if tries == 0 { repository.fetch_or_rebuild()? } else { repository.fetch()? };
            let mut machines = BTreeMap::new();
            for (machine, text) in &base.files {
                machines.insert(machine.clone(), read_records(text)?);
            }
            let before = merge(machines.iter());
            if !memory.joined {
                // What's already shared wins, and the rest is added to it. But what this machine
                // sent itself, before the answer got lost, isn't someone else's.
                let mine = machines.get(&memory.machine);
                let shared = |key: &str| before.get(key).filter(|record| !record.value.is_null());
                memory.pending.retain(|key, _| shared(key).is_none() || mine.is_some_and(|mine| mine.contains_key(key)));
                for (key, value) in &local {
                    if memory.pending.contains_key(key) {
                        continue;
                    }
                    if let Some(record) = shared(key) {
                        if store.is_work(key) && record.value != *value {
                            // Another one with the same name. It's older than any, so theirs keeps
                            // the name, and yours is copied before it's replaced.
                            memory.pending.insert(key.clone(), Record { value: value.clone(), time: Time::default() });
                        } else {
                            memory.seen.insert(key.clone(), value.clone());
                        }
                    } else {
                        // Later than if it was once shared and then removed.
                        let known = before.get(key).map_or(Time::default(), |record| record.time);
                        let time = known.after(self.changed_at(&*store, &changed, key))?;
                        memory.pending.insert(key.clone(), Record { value: value.clone(), time });
                    }
                }
                memory.joined = true;
                memory.old = false;
                memory.write(&self.memory_file())?;
            } else if memory.old {
                // From a version that didn't remember times. If the shared value is still the one
                // you last saw, your change came after it.
                for (key, record) in &mut memory.pending {
                    let seen = memory.seen.get(key).unwrap_or(&Value::Null);
                    if let Some(known) = before.get(key).filter(|known| known.value == *seen && known.time >= record.time) {
                        record.time = known.time.after(record.time.millis)?;
                    }
                }
                memory.old = false;
                memory.write(&self.memory_file())?;
            }
            let mine = machines.get(&memory.machine);
            // Work with a name that's new to this machine. If the others have had yours, even if
            // its answer got lost, then what they have now came after that.
            let is_new: BTreeSet<String> = memory
                .pending
                .keys()
                .filter(|key| store.is_work(key) && !memory.seen.contains_key(*key))
                .filter(|key| {
                    let sent = mine.and_then(|mine| mine.get(*key)).filter(|sent| !sent.value.is_null());
                    // Not something from before this machine used another repository.
                    !sent.is_some_and(|sent| memory.tried.get(*key).is_some_and(|first| *first <= sent.time))
                })
                .cloned()
                .collect();
            // Another one with that name was removed. That's not about yours, so it can have the name.
            for (key, record) in memory.pending.iter_mut().filter(|(key, record)| is_new.contains(*key) && !record.value.is_null()) {
                if let Some(removed) = before.get(key).filter(|known| known.value.is_null() && known.time >= record.time) {
                    record.time = removed.time.after(record.time.millis)?;
                }
            }
            // Anything newer from another machine wins, and needs no answer. The same value with a
            // newer time does count, because something between the two may still arrive.
            let mut changes = memory.pending.clone();
            changes.retain(|key, record| before.get(key).is_none_or(|known| known.time <= record.time && known != record));
            // Your own work and someone else's can get the same name before you see each other's.
            // Only this machine can tell, because it hasn't seen theirs. So theirs keeps the name,
            // also if it's older, and yours is copied below.
            changes.retain(|key, record| {
                let theirs = before.get(key).filter(|theirs| mine.and_then(|mine| mine.get(key)) != Some(theirs));
                let same_name = theirs.is_some_and(|theirs| !theirs.value.is_null() && theirs.value != record.value);
                !(is_new.contains(key) && same_name)
            });
            // What nobody else has ever had from you.
            let mut unshared = memory.pending.clone();
            unshared.retain(|key, record| {
                let is_new = if store.is_work(key) { is_new.contains(key) } else { !memory.seen.contains_key(key) };
                is_new && mine.and_then(|mine| mine.get(key)) != Some(record)
            });
            if changes.is_empty() && base.is_ready() {
                break (before, 0, unshared);
            }
            for (key, record) in &changes {
                memory.tried.entry(key.clone()).or_insert(record.time);
            }
            memory.write(&self.memory_file())?;
            let sent = changes.len();
            machines.entry(memory.machine.clone()).or_default().extend(changes);
            let text = write_records(&self.machine_name, &machines[&memory.machine]);
            if text.len() > git::MAX_FILE {
                return error("your themes are too big to sync. Remove some, or make them smaller");
            }
            // Never send something that no machine could read.
            read_records(&text)?;
            check()?;
            match repository.push(&base, &memory.machine, &text, &format!("Changes from {}", self.machine_name))? {
                git::Pushed::Arrived => break (merge(machines.iter()), sent, unshared),
                git::Pushed::LostRace => {}
                git::Pushed::Damaged(problem) if repaired => return Err(problem),
                git::Pushed::Damaged(problem) => {
                    repaired = true;
                    repository.rebuild(problem)?;
                    continue;
                }
            }
            // Another machine was faster. Look at its changes and try again.
            tries += 1;
            if tries == 5 {
                return error("other machines are syncing right now. It'll be tried again soon");
            }
            std::thread::sleep(std::time::Duration::from_millis(100 << tries));
        };

        let latest_times: Times = latest.iter().map(|(key, record)| (key.clone(), record.time)).collect();
        let wanted: Values = latest.into_iter().map(|(key, record)| (key, record.value)).collect();
        let mut incoming: Values = wanted
            .iter()
            .filter(|(key, value)| local.get(*key).unwrap_or(&Value::Null) != *value)
            .map(|(key, value)| (key.clone(), value.clone()))
            .collect();
        check()?;
        // Nobody may mistake these for changes of yours, nor what you've changed meanwhile for one
        // of these. That stays, also if you've changed it back, and is sent next time.
        let turn = self.journal_turn()?;
        let Look { local: mut after, changed: mut now_changed, .. } = self.write_down(&turn, store, &Values::new())?;
        incoming.retain(|key, _| now_changed.get(key) == changed.get(key) && !self.is_noted(key));
        if !incoming.is_empty() {
            for key in incoming.keys().filter(|key| store.is_work(key) && unshared.contains_key(*key) && local.contains_key(*key)).cloned().collect::<Vec<_>>() {
                store.keep_copy(&key, &wanted)?;
            }
            memory.arriving = incoming.clone();
            memory.arriving_times = incoming.keys().map(|key| (key.clone(), latest_times[key])).collect();
            memory.write(&self.memory_file())?;
            let applied = store.apply(&incoming, &local, &|key| self.is_noted(key));
            Look { local: after, changed: now_changed, .. } = self.write_down(&turn, store, &incoming)?;
            if applied.is_err() {
                // It only got part of the way. What you do from now on is told apart from that.
                memory.settle(&after);
                memory.write(&self.memory_file())?;
            }
            applied?;
        }
        let mut report = Report { sent, received: 0 };
        let keys: BTreeSet<&String> = local.keys().chain(after.keys()).chain(wanted.keys()).collect();
        let mut seen = Values::new();
        for key in keys {
            let (now, then) = (after.get(key), local.get(key));
            report.received += (now != then && now == wanted.get(key).filter(|value| !value.is_null())) as usize;
            // If it changed while this was running, remember the old value, so that the next
            // sync notices. If it couldn't be applied, that isn't a change you made.
            let known = if now == wanted.get(key).filter(|value| !value.is_null()) || now == then { now } else { then };
            // And then you haven't seen the others' change before you made yours.
            let yours = now_changed.get(key) != changed.get(key) || self.is_noted(key);
            if now == wanted.get(key).filter(|value| !value.is_null()) && !yours && let Some(time) = latest_times.get(key) {
                memory.times.insert(key.clone(), *time);
                if now.is_none() {
                    memory.tried.remove(key);
                }
            }
            // You've changed it since, so it's still something that they've never had.
            let still_unshared = unshared.contains_key(key) && now != wanted.get(key).filter(|value| !value.is_null());
            if let Some(value) = known.filter(|_| !still_unshared) {
                seen.insert(key.clone(), value.clone());
            }
        }
        memory.seen = seen;
        memory.arriving.clear();
        memory.arriving_times.clear();
        // Each has now arrived, or something newer won. Your next change comes after your last one,
        // whatever the clock says by then.
        for (key, record) in std::mem::take(&mut memory.pending) {
            let time = memory.times.entry(key).or_default();
            *time = (*time).max(record.time);
        }
        memory.write(&self.memory_file())?;
        Ok(report)
    }
}

/// A name for a machine or a journal that no other will have. It says nothing about you.
fn new_id() -> String {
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
    /// For something that takes no time.
    fn wait(path: &Path) -> Result<Lock, Error> {
        let file = fs::File::create(path).and_then(|file| file.lock().map(|()| file));
        file.map(Lock).map_err(|problem| Error(format!("couldn't lock the sync folder: {problem}")))
    }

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
