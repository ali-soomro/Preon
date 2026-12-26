//! Uses a stand-in for GitHub's `gh` tool, so nothing is created on GitHub.
use editor_sync::{Remote, github};
use std::{fs, os::unix::fs::PermissionsExt, path::PathBuf};

fn fake(name: &str, repo: &str) -> (PathBuf, PathBuf) {
    let folder = std::env::temp_dir().join(format!("editor-gh-{}-{name}", std::process::id()));
    let _ = fs::remove_dir_all(&folder);
    fs::create_dir_all(&folder).unwrap();
    let (program, log) = (folder.join("gh"), folder.join("log"));
    fs::write(&program, format!("#!/bin/sh\necho \"$*\" >> '{}'\ncase \"$1 $2\" in\n'api user') echo me ;;\n'api repos/'*) {repo} ;;\n'repo create') ;;\n*) exit 9 ;;\nesac\n", log.display())).unwrap();
    fs::set_permissions(&program, fs::Permissions::from_mode(0o755)).unwrap();
    (program, log)
}
const MISSING: &str = "echo 'gh: Not Found (HTTP 404)' >&2; exit 1";
fn about(name: &str, private: bool) -> String { format!("echo '{{\"full_name\":\"{name}\",\"private\":{private}}}'") }

#[test]
fn creates_only_when_needed_and_always_private() {
    let set_up = |program: &PathBuf| github::set_up(Some(program.clone()), "/usr/bin:/bin".into());
    let (program, log) = fake("new", MISSING);
    assert_eq!(set_up(&program).unwrap().address(), "https://github.com/me/preon-settings.git");
    assert!(fs::read_to_string(&log).unwrap().contains("repo create me/preon-settings --private"));
    let (program, log) = fake("exists", &about("Me/preon-settings", true));
    set_up(&program).unwrap();
    assert!(!fs::read_to_string(&log).unwrap().contains("create"));
    for (name, answer, problem) in [("public", about("me/preon-settings", false), "is public"), ("renamed", about("me/other", true), "renamed"),
        ("down", "echo 'HTTP 502' >&2; exit 1".into(), "502"), ("odd", "echo '{}'".into(), "renamed")] {
        let (program, log) = fake(name, &answer);
        let found = set_up(&program).unwrap_err().0;
        assert!(found.contains(problem), "{found}");
        assert!(!fs::read_to_string(&log).unwrap().contains("create"), "{name}");
    }
    assert!(github::set_up(None, "".into()).unwrap_err().0.contains("isn't installed"));
}

#[test]
fn public_repositories_are_refused_by_address_too() {
    let (program, _) = fake("address", &about("you/dots", false));
    for (address, good) in [("https://github.com/you/dots.git", false), ("git@github.com:you/dots.git", false), ("ssh://git@github.com/you/dots", false), ("https://example.com/you/dots", true)] {
        let remote = Remote::new(address, Some(program.clone()), "/usr/bin:/bin".into()).unwrap();
        assert_eq!(github::check_private(&remote).is_ok(), good, "{address}");
    }
    // If it can't be found out, nothing is sent.
    let (program, _) = fake("unknown", "echo 'HTTP 502' >&2; exit 1");
    let remote = Remote::new("https://GitHub.com/you/dots", Some(program), "/usr/bin:/bin".into()).unwrap();
    assert!(github::check_private(&remote).is_err());
}
