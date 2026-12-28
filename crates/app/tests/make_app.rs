//! Runs `mac/make-app.sh` with stand-ins for the tools, in a home folder of its own.
#![cfg(target_os = "macos")]
use std::{fs, os::unix::fs::PermissionsExt, path::Path, process::Command};

#[test]
fn the_app_gets_what_cargo_just_built() {
    let home = std::env::temp_dir().join(format!("editor-make-app-{}", std::process::id()));
    let _ = fs::remove_dir_all(&home);
    let tool = |path: &str, text: &str| {
        let path = home.join(path);
        fs::create_dir_all(path.parent().unwrap()).unwrap();
        fs::write(&path, format!("#!/bin/sh\n{text}\n")).unwrap();
        fs::set_permissions(&path, fs::Permissions::from_mode(0o755)).unwrap();
    };
    // Cargo can be set to build anywhere, and says where.
    let built = home.join("else\"where/editor");
    tool("else\"where/editor", "echo new");
    let line = |name: &str, path: String| format!(r#"{{"reason":"compiler-artifact","target":{{"name":"{name}"}},"executable":{path}}}"#);
    let lines = [line("gpui", "null".into()), line("editor", format!("{:?}", built.to_str().unwrap())), r#"{"reason":"build-finished","success":true}"#.into()];
    tool(".cargo/bin/cargo", &format!("cat <<'E'\n{}\nE", lines.join("\n")));
    for name in ["swift", "codesign"] { tool(&format!("bin/{name}"), ""); }
    tool("bin/iconutil", "touch \"$5\"");
    let make = || {
        let script = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../mac/make-app.sh");
        Command::new("/bin/sh").arg(script).env("HOME", &home).env("PATH", format!("{}:/usr/bin:/bin", home.join("bin").display())).output().unwrap()
    };
    let output = make();
    assert!(output.status.success(), "{output:?}");
    let app = home.join("Applications/Preon.app/Contents/MacOS/preon");
    assert_eq!(fs::read(&app).unwrap(), fs::read(&built).unwrap());
    // A build that fails installs nothing.
    fs::remove_file(&app).unwrap();
    tool(".cargo/bin/cargo", "exit 1");
    assert!(!make().status.success() && !app.exists());
    fs::remove_dir_all(&home).unwrap();
}
