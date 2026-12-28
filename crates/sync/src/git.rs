//! The little bit of Git that's needed. It never checks files out: it only reads and writes
//! Git's own storage, so nothing in the repository can end up somewhere it shouldn't.

use crate::{Error, error};
use serde_json::{Value, json};
use std::{
    ffi::OsString,
    io::{Read, Write},
    os::unix::process::CommandExt,
    path::{Path, PathBuf},
    process::{Command, Stdio},
    sync::atomic::{AtomicU64, Ordering},
    thread,
    time::{Duration, Instant},
};

const BRANCH: &str = "refs/heads/main";
/// Marks a repository as ours, so that sync can't write into one of your projects.
const MARKER: &str = "editor-sync.json";
const FOLDER: &str = "machines/";
pub(crate) const MAX_FILE: usize = 5_000_000;
const TIMEOUT: Duration = Duration::from_secs(45);

#[derive(Clone, Debug)]
pub struct Remote {
    address: String,
    /// The `gh` tool, which signs in to GitHub for us.
    pub(crate) gh: Option<PathBuf>,
    pub(crate) search_path: OsString,
}

impl Remote {
    /// Any Git address that you can already push to.
    pub fn new(address: &str, gh: Option<PathBuf>, search_path: OsString) -> Result<Self, Error> {
        let address = address.trim();
        let web = address.starts_with("https://");
        let ssh = address.starts_with("ssh://") || address.split_once(':').is_some_and(|(host, path)| {
            host.contains('@') && !host.starts_with('-') && !host.contains('/') && !path.is_empty() && !path.starts_with(':')
        });
        if !(web || ssh || address.starts_with('/')) || address.contains(char::is_whitespace) && !address.starts_with('/') {
            return error("that isn't the address of a Git repository. It should look like https://github.com/you/settings.git");
        }
        // It would be saved in plain text, and shown on screen.
        let sign_in = address.split_once("://").and_then(|(_, rest)| rest.split('/').next()?.rsplit_once('@')).map(|(user, _)| user);
        if sign_in.is_some_and(|user| web || user.contains(':') || user.contains("%3")) {
            return error("leave your name and password out of the address. Git will use the sign-in you already have");
        }
        Ok(Remote { address: address.to_string(), gh, search_path })
    }

    pub fn address(&self) -> &str {
        &self.address
    }

    /// `owner/name`, if this address really leads to GitHub. Your Git and SSH settings can
    /// give GitHub other names, so they're asked what the address means.
    pub(crate) fn on_github(&self) -> Result<Option<String>, Error> {
        if self.address.starts_with('/') {
            return Ok(None);
        }
        let ask = |program: &str, args: &[&str]| self.ask(program, args);
        let unsure = "couldn't find out where that address leads, so nothing was sent";
        // Git can be told to send to a different place than it reads from.
        if let Ok(rules) = ask("git", &["config", "--get-regexp", r"^url\..*\.pushinsteadof$"])?
            && rules.lines().filter_map(|rule| rule.split_once(' ')).any(|(_, start)| self.address.starts_with(start))
        {
            return error("your Git settings send that address somewhere else when pushing (pushInsteadOf). Use the address it leads to");
        }
        let Ok(address) = ask("git", &["ls-remote", "--get-url", "--", &self.address])? else { return error(unsure) };
        let Some((host, path, ssh)) = parts(&address) else { return Ok(None) };
        let host = if let Some(to) = ssh {
            // The same way as Git will connect, because that can have settings of its own. They can
            // also depend on the user and the port.
            let connect = format!("{} \"$@\"", self.ssh()?);
            let mut args = vec!["-c", &connect, "ssh", "-G"];
            args.extend(to.iter().map(String::as_str));
            let Ok(settings) = ask("sh", &args)? else { return error(unsure) };
            let Some(real) = settings.lines().find_map(|line| line.strip_prefix("hostname ")) else { return error(unsure) };
            real.trim_end_matches('.').to_ascii_lowercase()
        } else {
            host
        };
        Ok((host == "github.com" || host.ends_with(".github.com")).then_some(path))
    }

    /// Asks a tool something that has nothing to do with a repository.
    fn ask(&self, program: &str, args: &[&str]) -> Result<Result<String, String>, Error> {
        let mut command = Command::new(program);
        command.args(args).env("PATH", &self.search_path).env("LC_ALL", "C");
        outside_repositories(&mut command);
        tool(command)
    }

    /// How to run SSH: your own way if you have one, such as with another key.
    fn ssh(&self) -> Result<String, Error> {
        let mut ssh = self.ask("git", &["config", "--get", "core.sshCommand"])?.unwrap_or_default();
        if ssh.is_empty() {
            ssh = "ssh".into();
        }
        // Never wait for a question that nobody can see. Other programs don't know these options.
        if ssh.split(' ').next().is_some_and(|program| program.trim_matches(['"', '\'']).rsplit('/').next() == Some("ssh")) {
            ssh += " -o BatchMode=yes -o ConnectTimeout=15";
        }
        Ok(ssh)
    }
}

/// Leaves out the settings of the folder that the editor was started from, which can be someone
/// else's repository. They can make Git run any program.
pub(crate) fn outside_repositories(command: &mut Command) {
    command.current_dir("/");
    for (name, _) in std::env::vars_os().filter(|(name, _)| name.to_string_lossy().starts_with("GIT_")) {
        command.env_remove(name);
    }
}

/// The host, the path without `.git`, and what Git tells SSH to connect to, if it uses that.
fn parts(address: &str) -> Option<(String, String, Option<Vec<String>>)> {
    let (place, path, ssh) = match address.split_once("://") {
        Some((scheme, rest)) => rest.split_once('/').map(|(place, path)| (place, path, scheme.contains("ssh")))?,
        None if address.starts_with('/') => return None,
        None => address.split_once(':').map(|(place, path)| (place, path, true))?,
    };
    let (user, host) = place.rsplit_once('@').map_or((None, place), |(user, host)| (Some(user), host));
    // As in [::1]:22.
    let (host, port) = match host.strip_prefix('[').and_then(|host| host.split_once(']')) {
        Some((host, port)) => (host, port.strip_prefix(':')),
        None => host.split_once(':').map_or((host, None), |(host, port)| (host, Some(port))),
    };
    let mut to: Vec<String> = port.filter(|port| !port.is_empty()).into_iter().flat_map(|port| ["-p".into(), port.into()]).collect();
    // Whatever it is, it isn't an option.
    to.push("--".into());
    to.push(user.map_or(host.into(), |user| format!("{user}@{host}")));
    let path = path.trim_matches('/');
    let host = host.trim_end_matches('.').to_ascii_lowercase();
    Some((host, path.strip_suffix(".git").unwrap_or(path).to_string(), ssh.then_some(to)))
}

pub(crate) struct Repository<'a> {
    folder: PathBuf,
    remote: &'a Remote,
    allowed: &'a dyn Fn() -> bool,
    /// How Git runs SSH.
    ssh: String,
}

/// What became of a push.
pub(crate) enum Pushed {
    Arrived,
    /// Another machine pushed since the `Base`.
    LostRace,
    /// The copy on this computer doesn't work, such as after a power cut during the last push.
    Damaged(Error),
}

/// The state of the remote repository that a change is based on.
pub(crate) struct Base {
    commit: Option<String>,
    /// The contents of each machine's file.
    pub(crate) files: Vec<(String, String)>,
}

impl Base {
    /// Whether it has been set up for syncing.
    pub(crate) fn is_ready(&self) -> bool {
        self.commit.is_some()
    }
}

struct Output {
    ok: bool,
    out: Vec<u8>,
    log: String,
}

impl<'a> Repository<'a> {
    pub(crate) fn open(folder: &Path, remote: &'a Remote, allowed: &'a dyn Fn() -> bool) -> Result<Self, Error> {
        let repository = Repository { folder: folder.to_path_buf(), remote, allowed, ssh: remote.ssh()? };
        if !folder.join("HEAD").is_file() {
            std::fs::create_dir_all(folder).map_err(|problem| Error(format!("couldn't create the sync folder: {problem}")))?;
            repository.must(&["init", "--quiet", "--bare", "."], None)?;
        }
        Ok(repository)
    }

    /// If the copy on this computer is damaged, it makes a new one. There's nothing in it that
    /// isn't also on the server.
    pub(crate) fn fetch_or_rebuild(&mut self) -> Result<Base, Error> {
        let problem = match self.fetch() {
            Err(problem) if problem.0 == DAMAGED || problem.0.starts_with(UNKNOWN) || problem.0.starts_with(NO_REPOSITORY) => problem,
            result => return result,
        };
        self.rebuild(problem)
    }

    /// Makes a new copy. If that doesn't work either, it's still the same `problem`.
    pub(crate) fn rebuild(&mut self, problem: Error) -> Result<Base, Error> {
        let fresh = self.folder.with_extension("new");
        let _ = std::fs::remove_dir_all(&fresh);
        let base = Repository::open(&fresh, self.remote, self.allowed).and_then(|repository| repository.fetch());
        // The server has the same problem, so it isn't this copy.
        let Ok(base) = base else {
            let _ = std::fs::remove_dir_all(&fresh);
            return Err(problem);
        };
        let replaced = std::fs::remove_dir_all(&self.folder).and_then(|()| std::fs::rename(&fresh, &self.folder));
        replaced.map_err(|problem| Error(format!("couldn't repair the sync folder: {problem}")))?;
        Ok(base)
    }

    fn command(&self, args: &[&str]) -> Command {
        let mut command = Command::new("git");
        // Settings meant for your own work, such as hooks and signing, don't belong here.
        for setting in ["core.hooksPath=/dev/null", "commit.gpgSign=false", "gc.auto=200", "core.fsync=all", "maintenance.auto=false", "protocol.ext.allow=never"] {
            command.args(["-c", setting]);
        }
        if let Some(gh) = &self.remote.gh {
            // Only for GitHub, and only for these commands.
            let quoted = gh.to_string_lossy().replace('\'', r"'\''");
            command.args(["-c", "credential.https://github.com.helper="]);
            command.arg("-c").arg(format!("credential.https://github.com.helper=!'{quoted}' auth git-credential"));
        }
        for (name, _) in std::env::vars_os().filter(|(name, _)| name.to_string_lossy().starts_with("GIT_")) {
            command.env_remove(name);
        }
        command
            .args(args)
            .current_dir(&self.folder)
            .env("GIT_DIR", &self.folder)
            .env("PATH", &self.remote.search_path)
            // Never wait for a question that nobody can see.
            .env("GIT_TERMINAL_PROMPT", "0")
            .env("GIT_ASKPASS", "/usr/bin/false")
            .env("SSH_ASKPASS", "/usr/bin/false")
            .env("GIT_SSH_COMMAND", &self.ssh)
            .env("LC_ALL", "C")
            .env("GIT_AUTHOR_NAME", "Editor sync")
            .env("GIT_AUTHOR_EMAIL", "editor-sync@localhost")
            .env("GIT_COMMITTER_NAME", "Editor sync")
            .env("GIT_COMMITTER_EMAIL", "editor-sync@localhost");
        command
    }

    fn git(&self, args: &[&str], input: Option<&str>) -> Result<Output, Error> {
        run(self.command(args), input, self.allowed)
    }

    /// Runs a command that can only fail if something is wrong.
    fn must(&self, args: &[&str], input: Option<&str>) -> Result<String, Error> {
        let output = self.git(args, input)?;
        if !output.ok {
            return error(explain(&output.log, false));
        }
        String::from_utf8(output.out).map_err(|_| Error("a synced file is damaged".into()))
    }

    /// Reads the copy on this computer. If that fails, it's damaged.
    fn local(&self, args: &[&str]) -> Result<String, Error> {
        let output = self.git(args, None)?;
        if !output.ok {
            return error(DAMAGED);
        }
        String::from_utf8(output.out).map_err(|_| Error("a synced file is damaged".into()))
    }

    pub(crate) fn fetch(&self) -> Result<Base, Error> {
        let address = self.remote.address();
        let found = self.must(&["ls-remote", "--", address], None)?;
        let branches: Vec<&str> = found.lines().filter_map(|line| line.split_once('\t')).map(|(_, name)| name).filter(|name| name.starts_with("refs/heads/")).collect();
        if branches.is_empty() {
            return Ok(Base { commit: None, files: vec![] });
        }
        let not_ours = "that repository already has other things in it. Use an empty one, so nothing gets mixed up";
        if !branches.contains(&BRANCH) {
            return error(not_ours);
        }
        self.must(&["fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "--", address, &format!("+{BRANCH}:refs/remote")], None)?;
        // From here on, it's only about the copy on this computer.
        let commit = self.local(&["rev-parse", "--verify", "refs/remote^{commit}"])?.trim().to_string();
        let tree = self.local(&["ls-tree", "-r", "-z", "-l", &commit])?;
        let (mut files, mut ours) = (vec![], false);
        for entry in tree.split('\0').filter(|entry| !entry.is_empty()) {
            let Some((about, path)) = entry.split_once('\t') else { continue };
            let about: Vec<&str> = about.split_whitespace().collect();
            let [mode, "blob", hash, size] = about[..] else { continue };
            // Git can't read it, so it can't send a change either.
            let Ok(size) = size.parse::<usize>() else { return error(DAMAGED) };
            if mode != "100644" {
                continue;
            }
            ours |= path == MARKER;
            let machine = path.strip_prefix(FOLDER).and_then(|name| name.strip_suffix(".json"));
            if let Some(machine) = machine.filter(|name| is_machine(name)) {
                if size > MAX_FILE {
                    return error("a synced file is far too big");
                }
                files.push((machine.to_string(), self.local(&["cat-file", "blob", hash])?));
            }
        }
        if ours { Ok(Base { commit: Some(commit), files }) } else { error(not_ours) }
    }

    /// Adds a commit with this machine's file.
    pub(crate) fn push(&self, base: &Base, machine: &str, text: &str, message: &str) -> Result<Pushed, Error> {
        static NEXT: AtomicU64 = AtomicU64::new(0);
        let index = self.folder.join(format!("index-{}-{}", std::process::id(), NEXT.fetch_add(1, Ordering::Relaxed)));
        let result = self.push_with(&index, base, machine, text, message);
        let _ = std::fs::remove_file(&index);
        result
    }

    fn push_with(&self, index: &Path, base: &Base, machine: &str, text: &str, message: &str) -> Result<Pushed, Error> {
        let commit = match self.commit(index, base, machine, text, message) {
            Ok(commit) => commit,
            Err(problem) => return Ok(Pushed::Damaged(problem)),
        };
        // Only succeeds if the branch is still exactly where it was, or still doesn't exist.
        let lease = format!("--force-with-lease={BRANCH}:{}", base.commit.as_deref().unwrap_or(""));
        let output = self.git(&["push", "--quiet", "--porcelain", &lease, "--", self.remote.address(), &format!("{commit}:{BRANCH}")], None)?;
        if output.ok {
            return Ok(Pushed::Arrived);
        }
        let log = format!("{}\n{}", String::from_utf8_lossy(&output.out), output.log);
        let lost_race = ["stale info", "[rejected]", "fetch first", "non-fast-forward", "cannot lock ref", "reference already exists", "failed to update ref"];
        if lost_race.iter().any(|sign| log.contains(sign)) {
            return Ok(Pushed::LostRace);
        }
        // Git doesn't write a file again that's there already, even if it's damaged, and what it
        // says about that can look like an answer from the server. So read what was to be sent.
        let sent = format!("{commit}\n{}", base.commit.iter().map(|base| format!("^{base}\n")).collect::<String>());
        match self.git(&["pack-objects", "--quiet", "--revs", "--stdout"], Some(&sent)) {
            Ok(output) if !output.ok => Ok(Pushed::Damaged(Error(DAMAGED.into()))),
            _ => error(explain(&log, true)),
        }
    }

    /// Makes the commit in the copy on this computer.
    fn commit(&self, index: &Path, base: &Base, machine: &str, text: &str, message: &str) -> Result<String, Error> {
        let staged = |args: &[&str]| -> Result<String, Error> {
            let mut command = self.command(args);
            command.env("GIT_INDEX_FILE", index);
            let output = run(command, None, self.allowed)?;
            if output.ok { Ok(String::from_utf8_lossy(&output.out).trim().to_string()) } else { error(explain(&output.log, false)) }
        };
        let store = |text: &str| Ok::<_, Error>(self.must(&["hash-object", "-w", "--stdin"], Some(text))?.trim().to_string());
        let mut files = vec![(format!("{FOLDER}{machine}.json"), store(text)?)];
        match &base.commit {
            Some(commit) => drop(staged(&["read-tree", commit])?),
            None => {
                let marker: Value = json!({ "about": "Settings synced by the editor. Each file in machines/ belongs to one computer." });
                files.push((MARKER.into(), store(&format!("{marker:#}\n"))?));
            }
        }
        for (path, hash) in files {
            staged(&["update-index", "--add", "--cacheinfo", &format!("100644,{hash},{path}")])?;
        }
        let tree = staged(&["write-tree"])?;
        let mut commit = vec!["commit-tree", &tree, "-m", message];
        if let Some(parent) = &base.commit {
            commit.extend(["-p", parent]);
        }
        Ok(self.must(&commit, None)?.trim().to_string())
    }
}

fn is_machine(name: &str) -> bool {
    !name.is_empty() && name.len() <= 64 && name.bytes().all(|c| c.is_ascii_alphanumeric())
}

/// Runs a command, but never for longer than `TIMEOUT`.
/// It's stopped if `allowed` returns false.
fn run(mut command: Command, input: Option<&str>, allowed: &dyn Fn() -> bool) -> Result<Output, Error> {
    let mut child = command
        .stdin(if input.is_some() { Stdio::piped() } else { Stdio::null() })
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .process_group(0)
        .spawn()
        .map_err(|problem| match problem.kind() {
            std::io::ErrorKind::NotFound => Error("Git isn't installed".into()),
            _ => Error(format!("couldn't run Git: {problem}")),
        })?;
    if let (Some(text), Some(mut stdin)) = (input, child.stdin.take()) {
        let text = text.to_string();
        thread::spawn(move || stdin.write_all(text.as_bytes()));
    }
    let read = |mut pipe: Box<dyn Read + Send>| {
        thread::spawn(move || {
            let mut bytes = vec![];
            let _ = pipe.read_to_end(&mut bytes);
            bytes
        })
    };
    let (out, log) = (read(Box::new(child.stdout.take().unwrap())), read(Box::new(child.stderr.take().unwrap())));
    let (started, mut checked, mut stopped) = (Instant::now(), Instant::now(), false);
    let status = loop {
        if checked.elapsed() > Duration::from_millis(200) {
            checked = Instant::now();
            stopped = !allowed();
        }
        match child.try_wait() {
            Ok(Some(status)) => break status,
            Ok(None) if started.elapsed() < TIMEOUT && !stopped => thread::sleep(Duration::from_millis(5)),
            _ => {
                unsafe extern "C" {
                    fn kill(pid: i32, signal: i32) -> i32;
                }
                // SAFETY: a plain system call, for a process that hasn't been waited for yet.
                unsafe { kill(-(child.id() as i32), 9) };
                let _ = child.wait();
                return error(if stopped { crate::TURNED_OFF } else { "it took too long. Check your internet connection" });
            }
        }
    };
    let log = String::from_utf8_lossy(&log.join().unwrap_or_default()).into_owned();
    Ok(Output { ok: status.success(), out: out.join().unwrap_or_default(), log })
}

/// Runs a tool such as `gh`. The error is what it said.
pub(crate) fn tool(command: Command) -> Result<Result<String, String>, Error> {
    let output = run(command, None, &|| true)?;
    Ok(if output.ok { Ok(String::from_utf8_lossy(&output.out).trim().to_string()) } else { Err(output.log) })
}

const UNKNOWN: &str = "Git reported a problem: ";
const DAMAGED: &str = "the copy of your settings on this computer is damaged";
const NOT_SIGNED_IN: &str = "you aren't signed in, or this account can't use that repository";
const NO_REPOSITORY: &str = "that repository doesn't exist";

/// What went wrong, in plain words. Before `pushing`, reading has always worked.
fn explain(log: &str, pushing: bool) -> String {
    let has = |signs: &[&str]| signs.iter().any(|sign| log.contains(sign));
    if has(&["Could not resolve host", "Couldn't connect", "Failed to connect", "Network is unreachable", "Operation timed out", "Connection refused", "Connection timed out"]) {
        return "there's no connection to the server".into();
    }
    if has(&["Authentication failed", "could not read Username", "Permission denied (publickey", "terminal prompts disabled", "Invalid username or"]) {
        return NOT_SIGNED_IN.into();
    }
    if has(&["Host key verification failed"]) {
        return "this computer hasn't connected to that server before. Connect once with ssh in a terminal, then try again".into();
    }
    if has(&["Repository not found", "does not appear to be a git repository", "not found", "does not exist"]) {
        return format!("{NO_REPOSITORY}, or you can't see it");
    }
    if has(&["Write access to repository not granted", "protected branch", "[remote rejected]", "error: 403"]) {
        return if pushing { "you can read that repository, but not change it" } else { NOT_SIGNED_IN }.into();
    }
    let line = log.lines().find(|line| line.starts_with("fatal: ") || line.starts_with("error: ")).or(log.lines().next()).unwrap_or("");
    format!("{UNKNOWN}{}", line.trim_start_matches("fatal: ").trim_start_matches("error: "))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn refused_reading_isnt_refused_changing() {
        let folder = std::env::temp_dir().join(format!("editor-sync-refused-{}", std::process::id()));
        let _ = std::fs::remove_dir_all(&folder);
        std::fs::create_dir_all(&folder).unwrap();
        // Such as GitHub for someone else's repository, and other servers for one you may not see.
        let git = folder.join("git");
        let path = format!("{}:{}", folder.display(), std::env::var("PATH").unwrap());
        for (refused, expected) in [("ls-remote", "you aren't signed in, or this account can't use that repository"), ("push", "you can read that repository, but not change it")] {
            let text = format!("#!/bin/sh\nfor a; do [ \"$a\" = {refused} ] && {{ echo 'remote: Write access to repository not granted.' >&2; echo \"fatal: unable to access 'https://x/': The requested URL returned error: 403\" >&2; exit 128; }}; done\nPATH=${{PATH#*:}} exec git \"$@\"\n");
            std::fs::write(&git, text).unwrap();
            std::fs::set_permissions(&git, std::os::unix::fs::PermissionsExt::from_mode(0o755)).unwrap();
            let server = folder.join(format!("server-{refused}"));
            assert!(Command::new("git").args(["init", "--quiet", "--bare"]).arg(&server).status().unwrap().success());
            let remote = Remote::new(server.to_str().unwrap(), None, path.clone().into()).unwrap();
            let repository = Repository::open(&folder.join(refused), &remote, &|| true).unwrap();
            let result = repository.fetch().and_then(|base| repository.push(&base, "a", "{}", "x"));
            assert_eq!(result.err().unwrap().0, expected);
        }
    }

    #[test]
    fn addresses() {
        let new = |address| Remote::new(address, None, "".into());
        for good in ["https://github.com/you/settings.git", "git@github.com:you/settings.git", "ssh://git@host/x", "/tmp/my repo"] {
            assert!(new(good).is_ok(), "{good}");
        }
        for bad in ["", "--upload-pack=x", "ext::sh -c x", "http://x/y", "-oProxyCommand=x@y:z", "https://me:secret@host/x", "ssh://me:secret@host/x", "ssh://me%3Asecret@host/x", "https://token@host/x", "https://a b", "file.git"] {
            assert!(new(bad).is_err(), "{bad}");
        }
    }

    #[test]
    fn github_is_recognised_by_any_name() {
        use std::os::unix::fs::PermissionsExt;
        // Stand-ins that know one SSH nickname and one Git rewrite.
        let folder = std::env::temp_dir().join(format!("editor-names-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let script = |name: &str, text: &str| {
            std::fs::write(folder.join(name), format!("#!/bin/sh\n{text}\n")).unwrap();
            std::fs::set_permissions(folder.join(name), std::fs::Permissions::from_mode(0o755)).unwrap();
        };
        // It's asked in the same way as it's used to connect. Only one knows the name `mine`.
        script("ssh", "for to; do :; done; host=${to#*@}; case \"$to $*\" in review@shared*|shared*'-p 99 '*) host=github.com ;; esac; case \"$1 $2 $host\" in '-F mine mine') echo 'hostname github.com' ;; *' personal') echo 'hostname github.com' ;; *' broken') exit 1 ;; *) echo \"hostname $host\" ;; esac");
        script("other", "exit 0");
        let connect = |how: &str| std::fs::write(folder.join("how"), how).unwrap();
        connect("");
        let how = folder.join("how").display().to_string();
        script("git", &(format!("[ \"$2\" = --get ] && exec cat '{how}'\n") + "case \"$1 $4\" in config*) echo 'url.x.pushinsteadof https://moved.example/' ;; *' https://short.example/'*) echo git@personal:a/b.git ;; *) echo \"$4\" ;; esac"));
        let path: OsString = format!("{}:/usr/bin:/bin", folder.display()).into();
        let on_github = |address: &str| Remote::new(address, None, path.clone()).unwrap().on_github();
        for address in ["https://github.com/a/b.git", "https://GitHub.com/a/b/", "https://www.github.com/a/b", "git@github.com:a/b.git",
            "ssh://git@ssh.github.com:443/a/b.git", "git@personal:a/b.git", "https://short.example/x"] {
            assert_eq!(on_github(address).unwrap().as_deref(), Some("a/b"), "{address}");
        }
        for address in ["https://notgithub.com/a/b", "/tmp/github.com/a/b", "git@example.com:github.com/a"] {
            assert_eq!(on_github(address).unwrap(), None, "{address}");
        }
        assert_eq!(on_github("git@mine:a/b").unwrap(), None);
        for (address, found) in [("review@shared:a/b", Some("a/b")), ("ssh://review@shared/a/b", Some("a/b")), ("ssh://shared:99/a/b", Some("a/b")), ("git@shared:a/b", None), ("ssh://git@shared:98/a/b", None)] {
            assert_eq!(on_github(address).unwrap().as_deref(), found, "{address}");
        }
        assert_eq!(parts("ssh://me@[::1]:22/a/b.git").unwrap(), ("::1".into(), "a/b".into(), Some(vec!["-p".into(), "22".into(), "--".into(), "me@::1".into()])));
        connect("ssh -F mine");
        assert_eq!(on_github("git@mine:a/b").unwrap().as_deref(), Some("a/b"));
        connect("other");
        assert!(on_github("git@personal:a/b").is_err(), "it doesn't say where it leads");
        connect("");
        for address in ["git@github.com.:a/b.git", "ssh://git@github.com./a/b"] {
            assert_eq!(on_github(address).unwrap().as_deref(), Some("a/b"), "{address}");
        }
        assert!(on_github("git@broken:a/b").is_err() && on_github("https://moved.example/a/b").is_err());
    }
}
