//! Reading and writing files without ever leaving a half-written one behind.

use serde_json::{Value, json};
use std::{
    fs::{self, File},
    io::{self, Read, Seek, Write},
    os::unix::fs::{DirBuilderExt, MetadataExt, OpenOptionsExt, PermissionsExt, fchown},
    path::{Path, PathBuf},
    sync::atomic::{AtomicU64, Ordering},
    time::{Duration, SystemTime},
};

/// Identifies a version of a file on disk, to notice when another program changes it. A program
/// that keeps the length and sets the time back on purpose isn't noticed.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Stamp {
    modified: Option<SystemTime>,
    length: u64,
    /// Tells apart two files with the same time and length.
    inode: u64,
}

impl Stamp {
    pub fn of(metadata: &fs::Metadata) -> Self {
        Stamp { modified: metadata.modified().ok(), length: metadata.len(), inode: metadata.ino() }
    }

    pub fn changed_after(self, time: SystemTime) -> bool {
        self.modified.is_none_or(|modified| modified > time)
    }

    pub fn to_json(self) -> Value {
        let since = self.modified.and_then(|time| time.duration_since(SystemTime::UNIX_EPOCH).ok());
        json!({ "modified": since.map(|time| [time.as_secs(), time.subsec_nanos() as u64]), "length": self.length, "inode": self.inode })
    }

    pub fn from_json(value: &Value) -> Option<Self> {
        let time = &value["modified"];
        let modified = time[0].as_u64().zip(time[1].as_u64()).and_then(|(seconds, nanos)| {
            SystemTime::UNIX_EPOCH.checked_add(Duration::new(seconds, u32::try_from(nanos).ok().filter(|n| *n < 1_000_000_000)?))
        });
        Some(Stamp { modified, length: value["length"].as_u64()?, inode: value["inode"].as_u64()? })
    }
}

pub fn stamp(path: &Path) -> Option<Stamp> {
    fs::metadata(path).ok().map(|metadata| Stamp::of(&metadata))
}

/// Opens a file to read it. Anything but an ordinary file, such as a pipe, could wait forever or
/// never end.
fn open(path: &Path) -> io::Result<File> {
    // Then opening doesn't wait either, if it's replaced by a pipe just now.
    const DONT_WAIT: i32 = if cfg!(target_os = "macos") { 4 } else { 0o4000 };
    let check = |metadata: fs::Metadata| if metadata.is_file() { Ok(()) } else { Err(io::Error::other("it isn't a file")) };
    check(fs::metadata(path)?)?;
    let file = File::options().read(true).custom_flags(DONT_WAIT).open(path)?;
    check(file.metadata()?)?;
    Ok(file)
}

pub fn read(path: &Path) -> io::Result<(String, Option<Stamp>)> {
    let mut file = open(path)?;
    let stamp = Stamp::of(&file.metadata()?);
    let mut bytes = vec![];
    file.read_to_end(&mut bytes)?;
    // Showing damaged text would mean damaging the file on the next save, so refuse instead.
    let text = String::from_utf8(bytes).map_err(|_| io::Error::new(io::ErrorKind::InvalidData, "it isn't UTF-8 text"))?;
    Ok((text, Some(stamp)))
}

/// Reads a file of the editor's own, such as one from the settings folder.
pub fn read_config(path: &Path) -> io::Result<String> {
    Ok(read_config_with_time(path)?.0)
}

/// Also when this text was written. If the file is replaced meanwhile, both are of the old one.
pub fn read_config_with_time(path: &Path) -> io::Result<(String, Option<SystemTime>)> {
    read_settled(open(path)?, || ())
}

/// The text and the time have to belong together, but another program can write in the file
/// between the two. Then it's read again. `meanwhile` is for tests.
fn read_settled(mut file: File, mut meanwhile: impl FnMut()) -> io::Result<(String, Option<SystemTime>)> {
    for _ in 0..10 {
        let before = Stamp::of(&file.metadata()?);
        let mut text = String::new();
        file.rewind()?;
        file.read_to_string(&mut text)?;
        meanwhile();
        if Stamp::of(&file.metadata()?) == before {
            return Ok((text, before.modified));
        }
    }
    Err(io::Error::other("another program keeps changing it"))
}

/// A path that nothing has yet. The name of the file isn't in it, because that can be as long as
/// names can get.
fn unused_path(folder: &Path, ending: &str) -> PathBuf {
    static COUNT: AtomicU64 = AtomicU64::new(0);
    let time = SystemTime::now().duration_since(SystemTime::UNIX_EPOCH).map_or(0, |t| t.as_nanos());
    folder.join(format!(".{}-{}-{time}-{}.{ending}", crate::NAME, std::process::id(), COUNT.fetch_add(1, Ordering::Relaxed)))
}

/// Writes a new file next to the old one, then swaps it in. A crash at any point leaves
/// either the complete old file or the complete new one.
///
/// `expected` is the version it may replace. If another program changed the file since,
/// nothing is written.
pub fn write<'a>(path: &Path, expected: Option<Stamp>, parts: impl Iterator<Item = &'a str>) -> io::Result<Stamp> {
    // Save through a symlink instead of replacing it.
    let target = fs::canonicalize(path).unwrap_or_else(|_| path.to_path_buf());
    let folder = target.parent().ok_or_else(|| io::Error::other("no folder to save in"))?;
    let existing = fs::metadata(&target).ok();
    if existing.as_ref().is_some_and(|metadata| metadata.permissions().readonly()) {
        return Err(io::Error::new(io::ErrorKind::PermissionDenied, "the file is read-only"));
    }
    let aside = unused_path(folder, "tmp");
    // Others may read it once it's in its place, but not if that fails. So until then, it's in a
    // folder that only you can open.
    let temporary = aside.join("new");
    let mut ours = None;
    let result = (|| {
        fs::DirBuilder::new().mode(0o700).create(&aside)?;
        clear_access(&File::open(&aside)?);
        let mut file = File::options().write(true).create_new(true).open(&temporary)?;
        for part in parts {
            file.write_all(part.as_bytes())?;
        }
        match &existing {
            Some(existing) => give_access(&file, &target, existing)?,
            None => give_usual_access(&file, folder)?,
        }
        file.sync_all()?;
        // Taken before the swap, so a later change by another program can't be mistaken for ours.
        let written = Stamp::of(&file.metadata()?);
        ours = Some(written);
        replace(&temporary, &target, expected).inspect_err(|_| {
            // Who may use the old file was copied too, and that can forbid removing ours.
            if stamp(&temporary) == ours {
                clear_access(&file);
            }
        })?;
        Ok(written)
    })();
    if result.is_ok() {
        // Makes the new name survive a power cut too. Not every drive can do this.
        let _ = File::open(folder).and_then(|folder| folder.sync_all());
    }
    let result = clean_up(&temporary, ours, result);
    // Only works if nothing had to be kept in it.
    let _ = fs::remove_dir(&aside);
    result
}

/// Gives a new file, which nobody else can get to so far, what the old one had.
fn give_access(file: &File, old: &Path, existing: &fs::Metadata) -> io::Result<()> {
    let mut permissions = existing.permissions();
    // Its rights are for the old group. If that can't be kept, no other group gets them.
    if file.metadata()?.gid() != existing.gid() && fchown(file, None, Some(existing.gid())).is_err() {
        permissions.set_mode(permissions.mode() & !0o070);
    }
    if !keep_extras(old, file) {
        permissions.set_mode(permissions.mode() & !0o077);
    }
    file.set_permissions(permissions)
}

/// Gives a new file what any other new one in this folder gets, by making an empty one there.
fn give_usual_access(file: &File, folder: &Path) -> io::Result<()> {
    let path = unused_path(folder, "tmp");
    let empty = File::create_new(&path)?;
    let given = empty.metadata().and_then(|metadata| give_access(file, &path, &metadata));
    // What it got from the folder can forbid removing it.
    clear_access(&empty);
    let _ = fs::remove_file(&path);
    given
}

/// Deletes a file, but only if it's still the expected version.
pub fn remove(path: &Path, expected: Stamp) -> io::Result<()> {
    let folder = path.parent().ok_or_else(|| io::Error::other("no folder"))?;
    let aside = unused_path(folder, "deleted");
    // Move it out of the way first. Then nobody can change it between checking and deleting.
    fs::rename(path, &aside)?;
    if stamp(&aside) == Some(expected) {
        return fs::remove_file(&aside);
    }
    match replace(&aside, path, None) {
        Ok(()) => Err(io::Error::other("another program changed the file")),
        Err(_) => Err(io::Error::other(format!("another program changed the file. A version of it is in {}", aside.display()))),
    }
}

/// Removes the leftover file: the old version after a save, or our own text after a failure.
/// If it's anything else, another program saved in the middle of ours, so it's kept.
fn clean_up<T>(leftover: &Path, ours: Option<Stamp>, result: io::Result<T>) -> io::Result<T> {
    if result.is_err() && ours.is_some() && stamp(leftover).is_some_and(|found| Some(found) != ours) {
        let message = format!("another program was saving too. Its version is in {}", leftover.display());
        return Err(io::Error::other(message));
    }
    let _ = fs::remove_file(leftover);
    result
}

/// Puts `new` at `target`, but only if `target` is still the expected version.
fn replace(new: &Path, target: &Path, expected: Option<Stamp>) -> io::Result<()> {
    let conflict = || io::Error::other("another program changed the file. Save again to choose what to keep");
    let ours = stamp(new);
    match exchange(new, target, expected.is_some()) {
        // The old version is now at `new`, so it can be checked with no gap for others to slip into.
        Ok(()) if expected.is_none() || stamp(new) == expected => Ok(()),
        Ok(()) => {
            put_back(new, target, ours)?;
            Err(conflict())
        }
        Err(error) if matches!(error.kind(), io::ErrorKind::NotFound | io::ErrorKind::AlreadyExists) => Err(conflict()),
        // Some drives, such as network ones and USB sticks for Windows, can't swap. Check just
        // before replacing instead. That leaves a moment in which another program could save.
        Err(error) if error.kind() == io::ErrorKind::Unsupported => {
            if stamp(target) != expected {
                return Err(conflict());
            }
            fs::rename(new, target)
        }
        Err(error) => Err(error),
    }
}

/// Undoes a swap: `held` is someone else's version, and `target` has ours, which was `placed`
/// there. If something newer was saved meanwhile, that's what stays.
fn put_back(held: &Path, target: &Path, mut placed: Option<Stamp>) -> io::Result<()> {
    for _ in 0..20 {
        let holding = stamp(held);
        exchange(held, target, true)?;
        // Out comes what was put there, unless someone saved in between. Then that goes back.
        if stamp(held) == placed {
            return Ok(());
        }
        placed = holding;
    }
    Ok(())
}

/// Copies what else belongs to a file, such as its tags in the Finder and who may use it. Not
/// every drive has these, and the text matters more. Returns whether the same people are kept out.
#[cfg(target_os = "macos")]
fn keep_extras(from: &Path, to: &File) -> bool {
    use std::{ffi::{c_int, c_void}, os::fd::AsRawFd};
    const ATTRIBUTES: u32 = 4;
    unsafe extern "C" {
        fn fcopyfile(from: c_int, to: c_int, state: *mut c_void, flags: u32) -> c_int;
        fn acl_get_fd(file: c_int) -> *mut c_void;
        fn acl_set_fd(file: c_int, list: *mut c_void) -> c_int;
        fn acl_free(list: *mut c_void) -> c_int;
    }
    let Ok(from) = open(from) else { return false };
    // SAFETY: both files stay open during the calls, copying needs no state, and the list is
    // freed here.
    unsafe {
        fcopyfile(from.as_raw_fd(), to.as_raw_fd(), std::ptr::null_mut(), ATTRIBUTES);
        // `fcopyfile` would leave out what the old file got from its folder.
        let list = acl_get_fd(from.as_raw_fd());
        if list.is_null() {
            return true;
        }
        let kept = acl_set_fd(to.as_raw_fd(), list) == 0;
        acl_free(list);
        kept
    }
}

#[cfg(not(target_os = "macos"))]
fn keep_extras(_: &Path, _: &File) -> bool {
    true
}

/// Takes the access list off a file or folder of our own.
#[cfg(target_os = "macos")]
fn clear_access(file: &File) {
    use std::{ffi::{c_int, c_void}, os::fd::AsRawFd};
    unsafe extern "C" {
        fn acl_init(count: c_int) -> *mut c_void;
        fn acl_set_fd(file: c_int, list: *mut c_void) -> c_int;
        fn acl_free(list: *mut c_void) -> c_int;
    }
    // SAFETY: the list is made and freed here, and the file stays open during the call.
    unsafe {
        let list = acl_init(0);
        if !list.is_null() {
            acl_set_fd(file.as_raw_fd(), list);
            acl_free(list);
        }
    }
}

#[cfg(not(target_os = "macos"))]
fn clear_access(_: &File) {}

/// Swaps two files in one step, or moves `new` to `target` if nothing is there.
#[cfg(target_os = "macos")]
fn exchange(new: &Path, target: &Path, swap: bool) -> io::Result<()> {
    use std::{ffi::{CString, c_char, c_int, c_uint}, os::unix::ffi::OsStrExt};
    const RENAME_SWAP: c_uint = 2;
    const RENAME_EXCL: c_uint = 4;
    unsafe extern "C" {
        fn renamex_np(from: *const c_char, to: *const c_char, flags: c_uint) -> c_int;
    }
    let (new, target) = (CString::new(new.as_os_str().as_bytes())?, CString::new(target.as_os_str().as_bytes())?);
    // SAFETY: both are valid C strings that outlive the call.
    let result = unsafe { renamex_np(new.as_ptr(), target.as_ptr(), if swap { RENAME_SWAP } else { RENAME_EXCL }) };
    if result == 0 { Ok(()) } else { Err(io::Error::last_os_error()) }
}

#[cfg(not(target_os = "macos"))]
fn exchange(_: &Path, _: &Path, _: bool) -> io::Result<()> {
    Err(io::ErrorKind::Unsupported.into())
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::os::unix::fs::symlink;

    fn folder(name: &str) -> std::path::PathBuf {
        let folder = std::env::temp_dir().join(format!("editor-files-{}-{name}", std::process::id()));
        let _ = fs::remove_dir_all(&folder);
        fs::create_dir_all(&folder).unwrap();
        folder
    }

    #[test]
    fn saving_keeps_permissions_and_symlinks() {
        let folder = folder("keep");
        let (real, link) = (folder.join("real.sh"), folder.join("link.sh"));
        fs::write(&real, "old").unwrap();
        fs::set_permissions(&real, fs::Permissions::from_mode(0o750)).unwrap();
        symlink(&real, &link).unwrap();
        let written = write(&link, stamp(&link), ["new ", "漢字"].into_iter()).unwrap();
        assert_eq!(stamp(&link), Some(written), "our own save must not look like someone else's");
        assert_eq!(fs::read_to_string(&real).unwrap(), "new 漢字");
        assert!(fs::symlink_metadata(&link).unwrap().is_symlink());
        assert_eq!(fs::metadata(&real).unwrap().permissions().mode() & 0o777, 0o750);
        assert_eq!(fs::read_dir(&folder).unwrap().count(), 2, "a temporary file was left behind");
    }

    #[test]
    #[cfg(target_os = "macos")]
    fn saving_keeps_tags_and_access() {
        use std::process::Command;
        let folder = folder("extras");
        let path = folder.join("a.txt");
        fs::write(&path, "old").unwrap();
        let run = |program: &str, args: &[&str]| {
            let output = Command::new(program).args(args).arg(&path).output().unwrap();
            assert!(output.status.success(), "{output:?}");
            String::from_utf8(output.stdout).unwrap()
        };
        run("/usr/bin/xattr", &["-w", "com.apple.metadata:_kMDItemUserTags", "red"]);
        run("/bin/chmod", &["+a", "everyone deny execute"]);
        let written = write(&path, stamp(&path), ["new"].into_iter()).unwrap();
        assert_eq!((fs::read_to_string(&path).unwrap(), stamp(&path)), ("new".into(), Some(written)));
        assert_eq!(run("/usr/bin/xattr", &["-p", "com.apple.metadata:_kMDItemUserTags"]).trim(), "red");
        assert!(run("/bin/ls", &["-le"]).contains("deny execute"));
        assert_eq!(fs::read_dir(&folder).unwrap().count(), 1);
    }

    #[test]
    #[cfg(target_os = "macos")]
    fn only_those_who_may_read_the_file_can_read_it_during_a_save() {
        use std::process::Command;
        let folder = folder("private");
        let run = |program: &str, args: &[&str], path: &Path| {
            let output = Command::new(program).args(args).arg(path).output().unwrap();
            assert!(output.status.success(), "{output:?}");
            String::from_utf8(output.stdout).unwrap()
        };
        let access = |path: &Path| run("/bin/ls", &["-led"], path).lines().skip(1).map(|line| line.trim().to_string()).collect::<Vec<_>>();
        // New files in this folder can be read by everyone, and this one only by you.
        run("/bin/chmod", &["+a", "everyone allow read,file_inherit,directory_inherit"], &folder);
        let path = folder.join("a.txt");
        fs::write(&path, "old").unwrap();
        assert_eq!(access(&path), ["0: group:everyone inherited allow read"]);
        run("/bin/chmod", &["-N"], &path);
        fs::set_permissions(&path, fs::Permissions::from_mode(0o600)).unwrap();
        let looked = || ["key", "more"].into_iter().inspect(|_| {
            // The new file gets its rights before it's certain that it can go in its place, so
            // it's the folder it's in that has to be private.
            let found = fs::read_dir(&folder).unwrap().map(|entry| entry.unwrap().path()).find(|other| other.file_name().unwrap().as_encoded_bytes()[0] == b'.').unwrap();
            let metadata = fs::metadata(&found).unwrap();
            assert_eq!((metadata.is_dir(), metadata.permissions().mode() & 0o077), (true, 0));
            assert!(access(&found).is_empty(), "{:?}", access(&found));
        });
        write(&path, stamp(&path), looked()).unwrap();
        assert_eq!((fs::read_to_string(&path).unwrap().as_str(), access(&path).len()), ("keymore", 0));
        // The same goes for the first save of a file. After that, it's like any other new one.
        let (path, usual) = (folder.join("new.txt"), folder.join("usual.txt"));
        assert!(write(&path, None, looked().inspect(|_| fs::write(&path, "theirs").unwrap())).is_err());
        assert_eq!((fs::read_to_string(&path).unwrap().as_str(), fs::read_dir(&folder).unwrap().count()), ("theirs", 2));
        fs::remove_file(&path).unwrap();
        write(&path, None, looked()).unwrap();
        fs::write(&usual, "").unwrap();
        let rights = |path: &Path| (access(path), fs::metadata(path).unwrap().gid(), fs::metadata(path).unwrap().permissions().mode());
        assert_eq!((rights(&path), access(&path).len()), (rights(&usual), 1));
        assert_eq!(fs::read_dir(&folder).unwrap().count(), 3);
        // What the file got from its folder stays, and so does its group.
        let path = folder.join("b.txt");
        fs::write(&path, "old").unwrap();
        fs::set_permissions(&path, fs::Permissions::from_mode(0o640)).unwrap();
        let groups = run("/usr/bin/id", &["-G"], Path::new("--"));
        let usual = fs::metadata(&path).unwrap().gid();
        let other = groups.split_whitespace().map(|group| group.parse().unwrap()).find(|group: &u32| *group != usual).unwrap();
        fchown(File::open(&path).unwrap(), None, Some(other)).unwrap();
        write(&path, stamp(&path), ["new"].into_iter()).unwrap();
        let after = fs::metadata(&path).unwrap();
        assert_eq!((access(&path), after.gid(), after.permissions().mode() & 0o777), (vec!["0: group:everyone inherited allow read".to_string()], other, 0o640));
    }

    #[test]
    fn long_names_can_be_saved_and_deleted() {
        let folder = folder("long");
        let path = folder.join("a".repeat(255));
        fs::write(&path, "old").unwrap();
        write(&path, stamp(&path), ["new"].into_iter()).unwrap();
        assert_eq!(fs::read_to_string(&path).unwrap(), "new");
        remove(&path, stamp(&path).unwrap()).unwrap();
        assert_eq!(fs::read_dir(&folder).unwrap().count(), 0);
    }

    #[test]
    fn a_pipe_is_refused_at_once() {
        let path = folder("pipe").join("a.txt");
        assert!(std::process::Command::new("mkfifo").arg(&path).status().unwrap().success());
        let (send, answers) = std::sync::mpsc::channel();
        std::thread::spawn(move || {
            for path in [&path, Path::new("/dev/null"), path.parent().unwrap()] {
                send.send(read(path).unwrap_err().to_string()).unwrap();
            }
        });
        for _ in 0..3 {
            assert_eq!(answers.recv_timeout(Duration::from_secs(20)).expect("it waits for the pipe"), "it isn't a file");
        }
    }

    #[test]
    #[cfg(target_os = "macos")]
    fn a_save_that_isnt_allowed_leaves_nothing_behind() {
        let folder = folder("denied");
        let path = folder.join("a.txt");
        let chmod = |args: &[&str]| assert!(std::process::Command::new("/bin/chmod").args(args).arg(&path).status().unwrap().success());
        for list in ["everyone deny delete", "everyone deny write,delete,append,writeattr,writeextattr,chown"] {
            fs::write(&path, "old").unwrap();
            chmod(&["+a", list]);
            for _ in 0..2 { assert!(write(&path, stamp(&path), ["new"].into_iter()).is_err()); }
            assert_eq!((fs::read_to_string(&path).unwrap().as_str(), fs::read_dir(&folder).unwrap().count()), ("old", 1), "{list}");
            chmod(&["-N"]);
        }
    }

    #[test]
    fn text_and_time_belong_together() {
        let path = folder("settled").join("a.json");
        let write_at = |text: &str, seconds: u64| {
            // In place, so it stays the same file.
            fs::write(&path, text).unwrap();
            File::options().write(true).open(&path).unwrap().set_modified(SystemTime::UNIX_EPOCH + Duration::from_secs(seconds)).unwrap();
        };
        write_at("old", 1000);
        let mut times = 0;
        let found = read_settled(File::open(&path).unwrap(), || {
            times += 1;
            if times <= 2 { write_at(["new", "newer"][times - 1], 1000 + times as u64); }
        });
        assert_eq!(found.unwrap(), ("newer".into(), Some(SystemTime::UNIX_EPOCH + Duration::from_secs(1002))));
        assert_eq!(times, 3);
        assert!(read_settled(File::open(&path).unwrap(), || { times += 1; write_at("again", 1000 + times as u64); }).is_err());
    }

    #[test]
    fn a_change_during_the_save_is_kept() {
        let path = folder("race").join("a.txt");
        fs::write(&path, "old").unwrap();
        let before = stamp(&path);
        let parts = ["mine"].into_iter().inspect(|_| fs::write(&path, "theirs").unwrap());
        assert!(write(&path, before, parts).is_err());
        assert_eq!(fs::read_to_string(&path).unwrap(), "theirs");
        assert_eq!(fs::read_dir(path.parent().unwrap()).unwrap().count(), 1);
    }

    #[test]
    fn replacing_an_unexpected_version_puts_it_back() {
        let folder = folder("replace");
        let (new, target) = (folder.join("new"), folder.join("target"));
        fs::write(&new, "mine").unwrap();
        fs::write(&target, "theirs").unwrap();
        for expected in [stamp(&new), None] {
            assert!(replace(&new, &target, expected).is_err());
            assert_eq!(fs::read_to_string(&target).unwrap(), "theirs");
            assert_eq!(fs::read_to_string(&new).unwrap(), "mine");
        }
        // Deleted by another program: don't quietly bring it back.
        let before = stamp(&target);
        fs::remove_file(&target).unwrap();
        assert!(replace(&new, &target, before).is_err());
        replace(&new, &target, None).unwrap();
        assert_eq!(fs::read_to_string(&target).unwrap(), "mine");
    }

    #[test]
    #[cfg(target_os = "macos")]
    fn undoing_a_swap_keeps_the_newest_version() {
        let folder = folder("newest");
        let (held, target) = (folder.join("held"), folder.join("target"));
        fs::write(&held, "first").unwrap();
        fs::write(&target, "ours").unwrap();
        let ours = stamp(&target);
        // Someone saves again before it's undone.
        fs::write(&target, "second, newer").unwrap();
        put_back(&held, &target, ours).unwrap();
        assert_eq!(fs::read_to_string(&target).unwrap(), "second, newer");
        assert_eq!(fs::read_to_string(&held).unwrap(), "first", "and the other isn't lost");
    }

    #[test]
    fn only_the_expected_version_is_deleted() {
        let path = folder("remove").join("a.json");
        fs::write(&path, "old").unwrap();
        let old = stamp(&path).unwrap();
        fs::write(&path, "newer").unwrap();
        assert!(remove(&path, old).is_err());
        assert_eq!(fs::read_to_string(&path).unwrap(), "newer");
        remove(&path, stamp(&path).unwrap()).unwrap();
        assert_eq!(fs::read_dir(path.parent().unwrap()).unwrap().count(), 0);
    }

    #[test]
    fn someone_elses_text_is_never_deleted() {
        let folder = folder("leftover");
        let (leftover, other) = (folder.join("leftover"), folder.join("other"));
        fs::write(&leftover, "theirs").unwrap();
        fs::write(&other, "mine").unwrap();
        let failed = || Err::<(), _>(io::Error::other("conflict"));
        let error = clean_up(&leftover, stamp(&other), failed()).unwrap_err();
        assert!(error.to_string().contains("leftover") && leftover.exists());
        assert!(clean_up(&leftover, stamp(&leftover), failed()).is_err() && !leftover.exists());
    }

    #[test]
    fn a_failed_save_leaves_the_old_file() {
        let folder = folder("fail");
        let path = folder.join("a.txt");
        fs::write(&path, "old").unwrap();
        fs::set_permissions(&path, fs::Permissions::from_mode(0o444)).unwrap();
        assert!(write(&path, stamp(&path), ["new"].into_iter()).is_err());
        assert_eq!(fs::read_to_string(&path).unwrap(), "old");
        assert!(write(&folder.join("missing/a.txt"), None, ["new"].into_iter()).is_err());
        fs::write(folder.join("binary"), [0xff, 0xfe]).unwrap();
        assert!(read(&folder.join("binary")).is_err());
    }
}
