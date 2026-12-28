//! Syncing with the real settings folder, when a theme from another computer can't be put in place.

use editor::synced::SettingsFolder;
use editor_sync::*;
use serde_json::{Value, json};
use std::{fs, os::unix::fs::PermissionsExt, path::Path, process::Command};

struct Other(Values);

impl Store for Other {
    fn read(&mut self) -> Result<(Values, Vec<Unknown>), Error> {
        Ok((self.0.clone(), vec![]))
    }
    fn apply(&mut self, changes: &Values, _: &Values, _: &dyn Fn(&str) -> bool) -> Result<(), Error> {
        for (key, value) in changes {
            if value.is_null() { self.0.remove(key); } else { self.0.insert(key.clone(), value.clone()); }
        }
        Ok(())
    }
}

fn commits(folder: &Path) -> usize {
    let output = Command::new("git").current_dir(folder.join("server")).args(["rev-list", "--count", "main"]).output().unwrap();
    String::from_utf8_lossy(&output.stdout).trim().parse().unwrap()
}

/// Both computers have made "My theme". Yours is copied once, however often it's tried.
#[test]
fn a_theme_is_copied_only_once() {
    let mode = |path: &Path, mode: u32| fs::set_permissions(path, fs::Permissions::from_mode(mode)).unwrap();
    let ours = r##"{ "colors": { "background": "#000001" } }"##;
    let theirs = r##"{ "colors": { "background": "#000002" } }"##;
    // From a later version of the editor.
    let unknown = r##"{ "colors": { "brand new": "#000002" } }"##;
    for (case, locked, theirs) in [("fine", None, theirs), ("settings", Some("settings.json"), theirs), ("theme", Some("themes/My theme.json"), theirs), ("unknown", None, unknown)] {
        let folder = std::env::temp_dir().join(format!("editor-themes-{}/{case}", std::process::id()));
        let _ = fs::remove_dir_all(&folder);
        let config = folder.join("config");
        fs::create_dir_all(config.join("themes")).unwrap();
        // SAFETY: this is the only test in this program, and no other thread is running.
        unsafe { std::env::set_var("EDITOR_CONFIG_DIR", &config) };
        assert!(Command::new("git").current_dir(&folder).args(["init", "--quiet", "--bare", "server"]).status().unwrap().success());
        let remote = Remote::new(folder.join("server").to_str().unwrap(), None, std::env::var_os("PATH").unwrap()).unwrap();
        let mut other = Other(Values::new());
        let theirs_sync = Sync::new(folder.join("a"), "a");
        let ours_sync = Sync::new(folder.join("b"), "b");
        let mut sync_other = |set: &[(&str, Value)]| {
            other.0.extend(set.iter().map(|(name, value)| (name.to_string(), value.clone())));
            theirs_sync.run(&remote, &mut other, &|| true).unwrap();
            other.0.clone()
        };
        fs::write(config.join("settings.json"), r#"{ "font_size": 14 }"#).unwrap();
        fs::write(config.join("themes/Other.json"), "{}").unwrap();
        ours_sync.run(&remote, &mut SettingsFolder::default(), &|| true).unwrap();
        sync_other(&[]);

        let mine = config.join("themes/My theme.json");
        fs::write(&mine, ours).unwrap();
        sync_other(&[("themes/my theme", theirs.into()), ("settings/font_size", json!(20))]);
        if let Some(name) = locked { mode(&config.join(name), 0o444); }
        let mut after = vec![];
        for _ in 0..4 {
            assert_eq!(ours_sync.run(&remote, &mut SettingsFolder::default(), &|| true).is_err(), locked.is_some(), "{case}");
            after.push(commits(&folder));
        }
        assert_eq!(after[1..], [after[1]; 3], "{case}");
        if let Some(name) = locked { mode(&config.join(name), 0o644); }
        for _ in 0..2 { ours_sync.run(&remote, &mut SettingsFolder::default(), &|| true).unwrap(); }

        let mut names: Vec<_> = fs::read_dir(config.join("themes")).unwrap().map(|entry| entry.unwrap().file_name().into_string().unwrap()).collect();
        names.sort();
        let shared = sync_other(&[]);
        assert_eq!(shared["themes/my theme"], theirs, "{case}");
        if case == "unknown" {
            // It can't be used here, so yours stays where it is.
            assert_eq!((names, fs::read_to_string(&mine).unwrap()), (vec!["My theme.json".into(), "Other.json".into()], ours.into()));
        } else {
            assert_eq!(names, ["My theme 2.json", "My theme.json", "Other.json"], "{case}");
            assert_eq!((fs::read_to_string(&mine).unwrap(), &shared["themes/my theme 2"]), (theirs.into(), &json!(ours)), "{case}");
        }
        fs::remove_dir_all(&folder).unwrap();
    }
}
