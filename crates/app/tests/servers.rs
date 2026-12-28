//! Drives the whole window with servers that say just what each test needs, also what real ones
//! hardly ever do. See fake/server.py.

use editor::{keymap::{self, Command, Run}, workspace::Workspace};
use gpui::{Entity, Focusable, TestAppContext, VisualTestContext};
use serde_json::{Value, json};
use std::{fs, os::unix::fs::PermissionsExt, path::{Path, PathBuf}, sync::{Mutex, MutexGuard, OnceLock}, time::{Duration, Instant}};

/// One at a time, because some take the server away.
static TURN: Mutex<()> = Mutex::new(());

/// Where the programs are that stand in for the real ones.
fn programs() -> &'static Path {
    static PROGRAMS: OnceLock<PathBuf> = OnceLock::new();
    PROGRAMS.get_or_init(|| {
        let programs = folder("programs");
        for (name, text) in [
            ("clangd", include_str!("fake/server.py")),
            ("pyright-langserver", include_str!("fake/server.py")),
            ("ruff", "#!/bin/sh\necho ran >> ruff.log\ncat\n"),
        ] {
            fs::write(programs.join(name), text).unwrap();
            allow(&programs.join(name), true);
        }
        let path = std::env::var_os("PATH").unwrap();
        let path = std::env::join_paths([programs.clone()].into_iter().chain(std::env::split_paths(&path))).unwrap();
        // SAFETY: set once, before any test reads it.
        unsafe {
            std::env::set_var("PATH", path);
            std::env::set_var("EDITOR_CONFIG_DIR", folder("config"));
            std::env::set_var("EDITOR_DATA_DIR", folder("data"));
            std::env::set_var("EDITOR_PRACTICE_DIR", folder("practice"));
        }
        programs
    })
}

fn allow(program: &Path, start: bool) {
    fs::set_permissions(program, fs::Permissions::from_mode(if start { 0o755 } else { 0o644 })).unwrap();
}

fn folder(name: &str) -> PathBuf {
    let folder = std::env::temp_dir().join(format!("editor-servers-{}-{name}", std::process::id()));
    fs::create_dir_all(&folder).unwrap();
    folder.canonicalize().unwrap()
}

/// Changes what the server says. It can read this at any moment, so never while it's half written.
fn set_plan(folder: &Path, plan: &Value) {
    fs::write(folder.join("next.json"), plan.to_string()).unwrap();
    fs::rename(folder.join("next.json"), folder.join("fake.json")).unwrap();
}

/// A folder with these files, and what the server there says.
fn project(name: &str, plan: Value, files: &[(&str, &str)]) -> (MutexGuard<'static, ()>, PathBuf) {
    let turn = TURN.lock().unwrap_or_else(|poisoned| poisoned.into_inner());
    programs();
    let folder = folder(name);
    set_plan(&folder, &plan);
    files.iter().for_each(|(name, text)| fs::write(folder.join(name), text).unwrap());
    (turn, folder)
}

fn start<'a>(cx: &'a mut TestAppContext, files: &[PathBuf]) -> (Entity<Workspace>, &'a mut VisualTestContext) {
    cx.executor().allow_parking();
    cx.update(|cx| { keymap::load(cx); });
    let (workspace, cx) = cx.add_window_view(Workspace::new);
    cx.update(|window, cx| window.focus(&workspace.focus_handle(cx), cx));
    files.iter().for_each(|file| open(&workspace, cx, file));
    (workspace, cx)
}

fn open(workspace: &Entity<Workspace>, cx: &mut VisualTestContext, file: &Path) {
    workspace.update_in(cx, |w, window, cx| w.open(file.to_path_buf(), window, cx));
    cx.run_until_parked();
}

fn run(workspace: &Entity<Workspace>, cx: &mut VisualTestContext, command: Command) {
    workspace.update_in(cx, |w, window, cx| w.run(&Run(command), window, cx));
    cx.run_until_parked();
}

fn wait(what: &str, workspace: &Entity<Workspace>, cx: &mut VisualTestContext, done: impl Fn(&Workspace) -> bool) {
    let deadline = Instant::now() + Duration::from_secs(20);
    loop {
        cx.run_until_parked();
        if workspace.read_with(cx, |w, _| done(w)) { return; }
        if Instant::now() > deadline {
            workspace.read_with(cx, |w, _| panic!("timed out: {what}\nmessage {:?}\nproblems {:?}\n{}", w.message(), w.problems(), w.text()));
        }
        std::thread::sleep(Duration::from_millis(10));
    }
}

fn text(w: &Entity<Workspace>, cx: &mut VisualTestContext) -> String { w.read_with(cx, |w, _| w.text()) }
fn message(w: &Entity<Workspace>, cx: &mut VisualTestContext) -> String { w.read_with(cx, |w, _| w.message().to_string()) }

/// What the server was told, once it has heard this last thing this many times.
fn told(folder: &Path, last: &str, times: usize) -> Vec<String> {
    let deadline = Instant::now() + Duration::from_secs(20);
    loop {
        let log = fs::read_to_string(folder.join("fake.log")).unwrap_or_default();
        if log.lines().filter(|line| *line == last).count() >= times { return log.lines().map(String::from).collect(); }
        assert!(Instant::now() < deadline, "the server never got {last}:\n{log}");
        std::thread::sleep(Duration::from_millis(10));
    }
}

fn range(line: usize, from: usize, to: usize) -> Value {
    json!({ "start": { "line": line, "character": from }, "end": { "line": line, "character": to } })
}

fn error(file: &str, version: Value, message: &str) -> Value {
    json!({ "uri": format!("ROOT/{file}"), "version": version, "diagnostics": [{ "range": range(0, 0, 1), "message": message }] })
}

#[gpui::test]
fn errors_about_other_text_arent_shown(cx: &mut TestAppContext) {
    let (_turn, folder) = project("stale", json!({}), &[("a.py", "bad\n"), ("b.py", "b\n")]);
    let done = |text: &str| error("b.py", json!("LAST b.py"), text);
    let (w, cx) = start(cx, &[folder.join("b.py"), folder.join("a.py")]);
    // About the file as it was when you opened it the first time.
    told(&folder, "textDocument/didOpen a.py", 1);
    let plan = json!({ "after": {
        "textDocument/didOpen a.py": [error("a.py", json!("FIRST a.py"), "old"), done("one")],
        "textDocument/didChange a.py": [error("a.py", json!(null), "from before"), done("two")],
    } });
    set_plan(&folder, &plan);
    cx.simulate_keystrokes("cmd-w");
    fs::write(folder.join("a.py"), "good\n").unwrap();
    open(&w, cx, &folder.join("a.py"));
    for (keys, sign) in [("", "one"), ("x", "two")] {
        cx.simulate_input(keys);
        cx.simulate_keystrokes("ctrl-tab");
        wait(sign, &w, cx, |w| w.problems() == [sign]);
        cx.simulate_keystrokes("ctrl-tab");
        assert_eq!(w.read_with(cx, |w, _| (w.text().contains("good"), w.problems())), (true, vec![]), "{sign}");
    }
}

#[gpui::test]
fn a_rename_for_another_file_or_text_changes_nothing(cx: &mut TestAppContext) {
    let edit = |version: Value| json!({ "documentChanges": [{ "textDocument": { "uri": "ROOT/a.cpp", "version": version },
        "edits": [{ "range": range(1, 4, 7), "newText": "bar" }] }] });
    let plan = |version: Value, wait: &[&str]| json!({ "wait": wait, "answers": { "textDocument/rename": edit(version) } });
    let (_turn, folder) = project("rename", json!({}), &[("a.cpp", "\nint foo;\n"), ("b.cpp", "int b;\n")]);
    let (w, cx) = start(cx, &[folder.join("b.cpp"), folder.join("a.cpp")]);
    cx.simulate_keystrokes("enter cmd-z down cmd-right left");
    let rename = |cx: &mut VisualTestContext| {
        cx.simulate_keystrokes("f2");
        cx.simulate_input("bar");
        cx.simulate_keystrokes("enter");
        wait("an answer", &w, cx, |w| !w.message().is_empty());
    };
    // For the text before what you typed. Then a real one, and one that doesn't say.
    set_plan(&folder, &plan(json!("FIRST a.cpp"), &[]));
    rename(cx);
    assert_eq!(text(&w, cx), "\nint foo;\n");
    assert!(message(&w, cx).contains("changed meanwhile"), "{}", message(&w, cx));
    for version in [json!("LAST a.cpp"), json!(null)] {
        set_plan(&folder, &plan(version, &[]));
        rename(cx);
        assert_eq!(text(&w, cx), "\nint bar;\n");
        cx.simulate_keystrokes("cmd-z");
        run(&w, cx, Command::Cancel);
    }

    // Or it's for text that you've thrown away, and what's on disk only looks the same there.
    fs::write(folder.join("c.cpp"), "int foo;\n").unwrap();
    open(&w, cx, &folder.join("c.cpp"));
    told(&folder, "textDocument/didOpen c.cpp", 1);
    cx.simulate_keystrokes("cmd-w");
    for version in [json!("LAST c.cpp"), json!(null)] {
        let mut both = edit(json!("LAST a.cpp"));
        let there = json!({ "textDocument": { "uri": "ROOT/c.cpp", "version": version }, "edits": [{ "range": range(0, 4, 7), "newText": "bar" }] });
        both["documentChanges"].as_array_mut().unwrap().push(there);
        set_plan(&folder, &json!({ "answers": { "textDocument/rename": both } }));
        rename(cx);
        let same = version.is_string();
        assert_eq!(text(&w, cx), if same { "\nint foo;\n" } else { "\nint bar;\n" });
        assert_eq!(message(&w, cx).contains("c.cpp changed meanwhile"), same, "{}", message(&w, cx));
        assert_eq!(w.read_with(cx, |w, _| w.tab_names().len()), if same { 2 } else { 3 });
    }
    cx.simulate_keystrokes("cmd-z ctrl-tab cmd-z cmd-w");
    assert_eq!(w.read_with(cx, |w, _| (w.tab_names(), w.text())), (vec!["b.cpp".into(), "a.cpp".into()], "\nint foo;\n".into()));

    // And one that comes after you've saved the file under another name.
    set_plan(&folder, &plan(json!(null), &["textDocument/rename"]));
    cx.simulate_keystrokes("f2");
    cx.simulate_input("bar");
    cx.simulate_keystrokes("enter cmd-shift-s");
    let copy = folder.join("copy.cpp");
    cx.simulate_new_path_selection(|_| Some(copy));
    wait("the new name", &w, cx, |w| w.message().starts_with("Saved"));
    fs::write(folder.join("go"), "").unwrap();
    wait("the answer", &w, cx, |w| !w.message().starts_with("Saved"));
    assert!(message(&w, cx).starts_with("Cancelled"), "{}", message(&w, cx));
    assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["b.cpp", "copy.cpp"]);
}

#[gpui::test]
fn errors_go_when_their_server_does(cx: &mut TestAppContext) {
    let plan = json!({ "after": { "textDocument/didOpen a.py": [error("a.py", json!(null), "old")] } });
    let mut plan = plan;
    plan["after"]["textDocument/didOpen a.py"][0]["version"] = json!("LAST a.py");
    let (_turn, folder) = project("gone", plan.clone(), &[("a.py", "x = y\n")]);
    let (w, cx) = start(cx, &[folder.join("a.py")]);
    wait("the error", &w, cx, |w| w.problems() == ["old"]);
    plan["die"] = json!(["textDocument/didChange"]);
    set_plan(&folder, &plan);
    cx.simulate_input("x");
    wait("the end of the server", &w, cx, |w| w.message().contains("stopped: it broke"));
    assert!(w.read_with(cx, |w, _| w.problems().is_empty()));

    // The same if you restart it, and it doesn't start again.
    run(&w, cx, Command::RestartServer);
    wait("the error again", &w, cx, |w| w.problems() == ["old"]);
    allow(&programs().join("pyright-langserver"), false);
    run(&w, cx, Command::RestartServer);
    allow(&programs().join("pyright-langserver"), true);
    assert!(message(&w, cx).starts_with("Couldn't start"), "{}", message(&w, cx));
    assert!(w.read_with(cx, |w, _| w.problems().is_empty()));
}

#[gpui::test]
fn a_server_that_starts_later_gets_every_open_file(cx: &mut TestAppContext) {
    let (_turn, folder) = project("later", json!({}), &[("a.py", "a = 1\n"), ("b.py", "b = 1\n"), ("c.py", "c = 1\n")]);
    allow(&programs().join("pyright-langserver"), false);
    let (w, cx) = start(cx, &[folder.join("a.py")]);
    allow(&programs().join("pyright-langserver"), true);
    assert!(message(&w, cx).starts_with("Couldn't start"), "{}", message(&w, cx));
    // What changes before it starts is part of the text that it gets.
    cx.simulate_input("x");
    open(&w, cx, &folder.join("b.py"));
    open(&w, cx, &folder.join("c.py"));
    let opened = |last: &str, times: usize| {
        let mut names: Vec<_> = told(&folder, last, times).into_iter().filter(|line| line.starts_with("textDocument/did")).collect();
        names.sort();
        names
    };
    let each = ["a.py", "b.py", "c.py"].map(|name| format!("textDocument/didOpen {name}"));
    assert_eq!(opened(&each[2], 1), each);
    fs::remove_file(folder.join("fake.log")).unwrap();
    run(&w, cx, Command::RestartServer);
    assert_eq!(opened(&each[2], 1), each);
}

/// Such as when what it needs is broken, and you repair it.
#[gpui::test]
fn a_server_that_stopped_starts_again_with_the_next_file(cx: &mut TestAppContext) {
    let (_turn, folder) = project("again", json!({ "die": ["initialize"] }), &[("a.py", "a = 1\n"), ("b.py", "b = 1\n")]);
    let (w, cx) = start(cx, &[folder.join("a.py")]);
    wait("the end of the server", &w, cx, |w| w.message().contains("stopped: it broke"));
    set_plan(&folder, &json!({}));
    open(&w, cx, &folder.join("b.py"));
    told(&folder, "textDocument/didOpen a.py", 1);
    told(&folder, "textDocument/didOpen b.py", 1);
}

#[gpui::test]
fn formatting_runs_once_for_the_same_text(cx: &mut TestAppContext) {
    let (_turn, folder) = project("format", json!({}), &[("a.py", "a\n"), ("b.py", "b\n")]);
    let (w, cx) = start(cx, &[folder.join("a.py")]);
    let runs = || fs::read_to_string(folder.join("ruff.log")).unwrap_or_default().lines().count();
    w.update_in(cx, |w, window, cx| for _ in 0..3 { w.run(&Run(Command::Format), window, cx) });
    cx.run_until_parked();
    assert_eq!(runs(), 1);
    run(&w, cx, Command::Format);
    assert_eq!(runs(), 2);
    // Also if you go to another file meanwhile.
    open(&w, cx, &folder.join("b.py"));
    w.update_in(cx, |w, window, cx| for command in [Command::Format, Command::NextTab].repeat(3) { w.run(&Run(command), window, cx) });
    cx.run_until_parked();
    assert_eq!(runs(), 4);
}

/// Pyright counts such a line ending, and the editor doesn't.
#[gpui::test]
fn python_files_with_stray_carriage_returns_have_no_server(cx: &mut TestAppContext) {
    let (_turn, folder) = project("returns", json!({}), &[("a.py", "a = 1\rb = a\n#   a\n"), ("b.py", "a = 1\r\nc = 1\r\n"), ("c.cpp", "int a;\r\r\n")]);
    let (w, cx) = start(cx, &[folder.join("a.py")]);
    assert!(message(&w, cx).contains("carriage returns"), "{}", message(&w, cx));
    for keys in ["f2", "f12"] {
        cx.simulate_keystrokes(keys);
        assert!(message(&w, cx).contains("carriage returns"), "{}", message(&w, cx));
    }
    // Ordinary Windows line endings are fine, and so is C++.
    open(&w, cx, &folder.join("c.cpp"));
    told(&folder, "textDocument/didOpen c.cpp", 1);
    run(&w, cx, Command::Cancel);
    open(&w, cx, &folder.join("b.py"));
    assert_eq!(message(&w, cx), "");
    let log = told(&folder, "textDocument/didOpen b.py", 1);
    assert!(!log.contains(&"textDocument/didOpen a.py".to_string()), "{log:?}");
    // Nor is one changed from another file, where the server would mean other lines.
    let edits = json!([{ "range": range(0, 0, 1), "newText": "x" }, { "range": range(1, 4, 5), "newText": "x" }]);
    set_plan(&folder, &json!({ "answers": { "textDocument/rename": { "changes": { "ROOT/a.py": edits } } } }));
    cx.simulate_keystrokes("f2");
    cx.simulate_input("x");
    cx.simulate_keystrokes("enter");
    wait("an answer", &w, cx, |w| !w.message().is_empty());
    assert!(message(&w, cx).starts_with("a.py has stray carriage returns"), "{}", message(&w, cx));
    // Going there would end up in another line.
    set_plan(&folder, &json!({ "answers": { "textDocument/definition": { "uri": "ROOT/a.py", "range": range(1, 2, 3) } } }));
    for closed in [false, true] {
        cx.simulate_keystrokes("f12");
        wait("the other file", &w, cx, |w| w.text().contains('\r') && !w.text().contains("\r\n"));
        assert!(message(&w, cx).starts_with("Python support is off"), "{}", message(&w, cx));
        assert_eq!(w.read_with(cx, |w, _| (w.cursor().line, w.cursor().utf16)), (0, 0));
        if !closed { cx.simulate_keystrokes("cmd-w"); }
        open(&w, cx, &folder.join("b.py"));
    }
    // One that you paste, and take away again.
    cx.write_to_clipboard(gpui::ClipboardItem::new_string("d\re".into()));
    cx.simulate_keystrokes("cmd-v");
    assert!(message(&w, cx).contains("carriage returns"), "{}", message(&w, cx));
    // Saving it doesn't hide that.
    cx.simulate_keystrokes("cmd-s");
    wait("the save", &w, cx, |w| !w.is_modified());
    assert!(message(&w, cx).starts_with("Saved b.py") && message(&w, cx).contains("carriage returns"), "{}", message(&w, cx));
    cx.simulate_input("x");
    cx.simulate_keystrokes("cmd-z cmd-z");
    let log = told(&folder, "textDocument/didOpen b.py", 2);
    assert!(!log.contains(&"textDocument/didChange b.py".to_string()), "{log:?}");
    cx.simulate_input("y");
    told(&folder, "textDocument/didChange b.py", 1);
    // One that's left when half of a line ending goes.
    w.update_in(cx, |w, window, cx| {
        for command in [Command::ReplaceAll, Command::ToggleRegex] { w.run(&Run(command), window, cx); }
    });
    cx.simulate_input("\\n");
    cx.run_until_parked();
    run(&w, cx, Command::ReplaceAll);
    wait("the message", &w, cx, |w| w.text() == "ya = 1\rc = 1\r");
    assert!(message(&w, cx).starts_with("Replaced 2") && message(&w, cx).contains("carriage returns"), "{}", message(&w, cx));
    cx.simulate_keystrokes("escape f12");
    assert!(message(&w, cx).contains("carriage returns"), "{}", message(&w, cx));
    // And one in new text, that's only Python once it has a name.
    run(&w, cx, Command::New);
    cx.write_to_clipboard(gpui::ClipboardItem::new_string("d\re".into()));
    cx.simulate_keystrokes("cmd-v cmd-s");
    assert_eq!(message(&w, cx), "");
    cx.simulate_new_path_selection(|_| Some(folder.join("new.py")));
    wait("the save", &w, cx, |w| !w.is_modified());
    assert!(message(&w, cx).contains("carriage returns"), "{}", message(&w, cx));
    run(&w, cx, Command::Cancel);
    run(&w, cx, Command::Complete);
    assert!(message(&w, cx).contains("carriage returns"), "{}", message(&w, cx));
}

/// What you ask for yourself says why nothing comes. Typing doesn't.
#[gpui::test]
fn completing_says_why_theres_nothing(cx: &mut TestAppContext) {
    let (_turn, folder) = project("why", json!({ "die": ["initialize"] }), &[("a.py", "a = 1\n"), ("a.txt", "a\n")]);
    let (w, cx) = start(cx, &[folder.join("a.py")]);
    wait("the end of the server", &w, cx, |w| w.message().contains("stopped: it broke"));
    for (file, why) in [("a.py", "The Python language server isn't running"), ("a.txt", "There's no language server for this file")] {
        open(&w, cx, &folder.join(file));
        for keys in ["ctrl-space", "f12", "f2"] {
            cx.simulate_keystrokes(keys);
            assert_eq!(message(&w, cx), why, "{keys}");
        }
        cx.simulate_input("x");
        assert_eq!(message(&w, cx), "");
    }
}

/// Half a rename would break the import.
#[gpui::test]
fn a_rename_that_cant_be_made_everywhere_changes_nothing(cx: &mut TestAppContext) {
    let edit = |line: usize, from: usize| json!({ "range": range(line, from, from + 5), "newText": "other" });
    let changes = json!({ "ROOT/defs.py": [edit(0, 0)], "ROOT/main.py": [edit(0, 17), edit(1, 0)] });
    let files = [("defs.py", "value = 1\n"), ("main.py", "from defs import value\nvalue\n# end\r")];
    let (_turn, folder) = project("half", json!({}), &files);
    let (w, cx) = start(cx, &[folder.join("defs.py")]);
    let rename = |cx: &mut VisualTestContext| {
        cx.simulate_keystrokes("f2");
        cx.simulate_input("other");
        cx.simulate_keystrokes("enter");
        wait("an answer", &w, cx, |w| !w.message().is_empty());
    };
    // Nor if the server leaves out what to change in one of them.
    for key in ["changes", "documentChanges"] {
        let half = if key == "changes" { json!({ "ROOT/defs.py": [edit(0, 0)], "ROOT/main.py": null }) } else {
            json!([{ "textDocument": { "uri": "ROOT/defs.py" }, "edits": [edit(0, 0)] }, { "textDocument": { "uri": "ROOT/main.py" }, "edits": null }])
        };
        set_plan(&folder, &json!({ "answers": { "textDocument/rename": { key: half } } }));
        rename(cx);
        assert_eq!((text(&w, cx).as_str(), message(&w, cx).as_str()), ("value = 1\n", "That can't be renamed"));
    }
    set_plan(&folder, &json!({ "answers": { "textDocument/rename": { "changes": changes } } }));
    rename(cx);
    assert!(message(&w, cx).starts_with("main.py has stray carriage returns"), "{}", message(&w, cx));
    assert_eq!((text(&w, cx).as_str(), w.read_with(cx, |w, _| w.tab_names())), ("value = 1\n", vec!["defs.py".to_string()]));
    fs::write(folder.join("main.py"), files[1].1.replace('\r', "\n")).unwrap();
    rename(cx);
    assert_eq!(text(&w, cx), "other = 1\n");
    cx.simulate_keystrokes("ctrl-tab");
    assert_eq!(text(&w, cx), "from defs import other\nother\n# end\n");
}

/// Pyright lists such a file twice, with the same edits.
#[gpui::test]
fn a_rename_changes_a_linked_file_once(cx: &mut TestAppContext) {
    let edit = |line: usize, from: usize| json!({ "range": range(line, from, from + 5), "newText": "other" });
    let used = [edit(0, 17), edit(1, 6)];
    let changes = json!({ "ROOT/defs.py": [edit(0, 0)], "ROOT/main.py": used, "ROOT/link.py": used });
    let files = [("defs.py", "value = 1\n"), ("main.py", "from defs import value\nprint(value)\n")];
    let (_turn, folder) = project("linked", json!({ "answers": { "textDocument/rename": { "changes": changes } } }), &files);
    std::os::unix::fs::symlink(folder.join("main.py"), folder.join("link.py")).unwrap();
    for open in [false, true] {
        let opened: Vec<_> = if open { vec!["main.py", "defs.py"] } else { vec!["defs.py"] };
        let (w, cx) = start(cx, &opened.iter().map(|name| folder.join(name)).collect::<Vec<_>>());
        cx.simulate_keystrokes("f2");
        cx.simulate_input("other");
        cx.simulate_keystrokes("enter");
        wait("an answer", &w, cx, |w| !w.message().is_empty());
        assert_eq!((text(&w, cx).as_str(), message(&w, cx).starts_with("Renamed in 2 files")), ("other = 1\n", true), "{}", message(&w, cx));
        assert_eq!(w.read_with(cx, |w, _| w.tab_names().len()), 2);
        cx.simulate_keystrokes("ctrl-tab");
        assert_eq!(text(&w, cx), "from defs import other\nprint(other)\n");
    }
}
