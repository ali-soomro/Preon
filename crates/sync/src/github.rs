//! Sets up a private repository on GitHub, using the sign-in of GitHub's own `gh` tool.

use crate::{Error, Remote, error, git::{outside_repositories, tool}};
use serde_json::Value;
use std::{ffi::OsString, path::{Path, PathBuf}, process::Command};

pub const NAME: &str = "preon-settings";

fn gh(program: &Path, search_path: &OsString, args: &[&str]) -> Result<Result<String, String>, Error> {
    let mut command = Command::new(program);
    command.args(args).env("PATH", search_path).env("GH_PROMPT_DISABLED", "1").env("NO_COLOR", "1").env_remove("GH_REPO");
    tool(command)
}

/// Finds your settings repository, or creates it. It's always private.
pub fn set_up(program: Option<PathBuf>, search_path: OsString) -> Result<Remote, Error> {
    let Some(program) = program else {
        return error("GitHub's gh tool isn't installed. Install it, or use the address of any private Git repository");
    };
    let run = |args: &[&str]| gh(&program, &search_path, args);
    let Ok(owner) = run(&["api", "user", "--hostname", "github.com", "--jq", ".login"])? else {
        return error("you aren't signed in to GitHub, or there's no connection. Run gh auth login in a terminal, then try again");
    };
    let full = format!("{owner}/{NAME}");
    match visibility(&run, &full)? {
        Some(true) => {}
        Some(false) => return error(format!("{full} is public, so anyone could read your settings. Make it private on GitHub first")),
        None => {
            let about = "My editor settings, synced automatically";
            if let Err(log) = run(&["repo", "create", &full, "--private", "--description", about])? {
                return error(format!("couldn't create the repository: {}", log.lines().next().unwrap_or("no reason given")));
            }
        }
    }
    Remote::new(&format!("https://github.com/{full}.git"), Some(program), search_path)
}

/// Whether a repository is private, or `None` if there isn't one.
fn visibility(run: &impl Fn(&[&str]) -> Result<Result<String, String>, Error>, full: &str) -> Result<Option<bool>, Error> {
    match run(&["api", &format!("repos/{full}"), "--hostname", "github.com"])? {
        Ok(text) => {
            let about: Value = serde_json::from_str(&text).unwrap_or_default();
            // A renamed repository leads to the new one, which may be something else entirely.
            if !about["full_name"].as_str().is_some_and(|name| name.eq_ignore_ascii_case(full)) {
                return error("the settings repository was renamed on GitHub. Use its new address instead");
            }
            match about["private"].as_bool() {
                Some(private) => Ok(Some(private)),
                None => error("GitHub gave an answer that doesn't make sense"),
            }
        }
        Err(log) if log.contains("404") => Ok(None),
        Err(log) => error(format!("GitHub reported a problem: {}", log.lines().next().unwrap_or(""))),
    }
}

/// Refuses a GitHub repository that isn't private. Called before every sync, because that
/// can change at any time.
pub fn check_private(remote: &Remote) -> Result<(), Error> {
    let Some(full) = remote.on_github()? else { return Ok(()) };
    let public = || error("that repository is public, so anyone could read your settings. Make it private to continue");
    if let Some(program) = &remote.gh {
        return match visibility(&|args: &[&str]| gh(program, &remote.search_path, args), &full)? {
            Some(true) => Ok(()),
            Some(false) => public(),
            None => error("that repository doesn't exist, or you can't see it"),
        };
    }
    // Without gh, find out whether someone who isn't signed in can see it.
    let mut stranger = Command::new("git");
    outside_repositories(&mut stranger);
    stranger
        .args(["-c", "credential.helper=", "ls-remote", "--quiet", "--", &format!("https://github.com/{full}.git"), "HEAD"])
        .env("PATH", &remote.search_path)
        .env("GIT_CONFIG_GLOBAL", "/dev/null")
        .env("GIT_CONFIG_NOSYSTEM", "1")
        .env("GIT_TERMINAL_PROMPT", "0")
        .env("GIT_ASKPASS", "/usr/bin/false")
        .env("HOME", "/var/empty");
    match tool(stranger)? {
        Ok(_) => public(),
        Err(log) if ["could not read Username", "terminal prompts disabled", "Authentication failed", "not found"].iter().any(|sign| log.contains(sign)) => Ok(()),
        Err(_) => error("couldn't check that the repository is private, so nothing was sent"),
    }
}
