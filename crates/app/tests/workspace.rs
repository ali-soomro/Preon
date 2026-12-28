//! Drives the whole window with key presses, using real files and the real clangd.

use editor::{keymap::{self, Command, QuitEditor, Run}, quit, workspace::Workspace};
use gpui::{Entity, Focusable, TestAppContext, VisualTestContext};
use std::{cell::RefCell, fs, path::{Path, PathBuf}, sync::{LazyLock, OnceLock, RwLock, RwLockReadGuard, RwLockWriteGuard}, time::{Duration, Instant}};

/// All tests share one folder with settings. One that changes the shortcuts there runs `alone`, or
/// the others would suddenly have no ⌘D.
static SETTINGS: RwLock<()> = RwLock::new(());

enum Turn { Shared(#[allow(dead_code)] RwLockReadGuard<'static, ()>), Alone(#[allow(dead_code)] RwLockWriteGuard<'static, ()>) }

impl Drop for Turn {
    fn drop(&mut self) {
        // Also if the test has failed, so the others don't fail with it.
        if let Turn::Alone(_) = self { remove_settings(); }
    }
}

fn remove_settings() {
    config();
    let data = editor::settings_screen::data_folder();
    let _ = (fs::remove_dir_all(data.join("sync")), fs::remove_file(data.join("sync-with.json")));
    for name in ["keybindings.json", "settings.json", "this-machine.json"] { let _ = fs::remove_file(config().join(name)); }
}

thread_local! { static TURN: RefCell<Option<Turn>> = const { RefCell::new(None) }; }

/// Until the end of the test, which has a thread of its own. Before `start`.
fn alone() {
    TURN.take();
    TURN.set(Some(Turn::Alone(SETTINGS.write().unwrap_or_else(|poisoned| poisoned.into_inner()))));
    remove_settings();
}
/// Tests that solve problems take turns, because they share one list of what is solved.
static PROGRESS: std::sync::Mutex<()> = std::sync::Mutex::new(());

fn config() -> &'static Path {
    static CONFIG: OnceLock<PathBuf> = OnceLock::new();
    CONFIG.get_or_init(|| {
        let folder = folder("config");
        // SAFETY: set once, before any test reads it.
        unsafe {
            std::env::set_var("EDITOR_CONFIG_DIR", &folder);
            std::env::set_var("EDITOR_DATA_DIR", self::folder("data"));
            std::env::set_var("EDITOR_PRACTICE_DIR", self::folder("practice").join("new"));
        }
        folder
    })
}

fn folder(name: &str) -> PathBuf {
    // An earlier run can have had the same process number.
    static RUN: LazyLock<u128> = LazyLock::new(|| std::time::UNIX_EPOCH.elapsed().unwrap().as_nanos());
    let folder = std::env::temp_dir().join(format!("editor-app-{}-{}-{name}", std::process::id(), *RUN));
    fs::create_dir_all(&folder).unwrap();
    folder.canonicalize().unwrap()
}

fn start<'a>(cx: &'a mut TestAppContext, files: &[&Path]) -> (Entity<Workspace>, &'a mut VisualTestContext) {
    config();
    if !TURN.with_borrow(|turn| matches!(turn, Some(Turn::Alone(_)))) {
        TURN.take();
        TURN.set(Some(Turn::Shared(SETTINGS.read().unwrap_or_else(|poisoned| poisoned.into_inner()))));
    }
    cx.executor().allow_parking();
    cx.update(|cx| { keymap::load(cx); });
    let (workspace, cx) = cx.add_window_view(Workspace::new);
    cx.update(|window, cx| window.focus(&workspace.focus_handle(cx), cx));
    for file in files {
        workspace.update_in(cx, |w, window, cx| w.open(file.to_path_buf(), window, cx));
        cx.run_until_parked();
    }
    (workspace, cx)
}

/// Waits for something that depends on the language server.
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

#[gpui::test]
fn typing_saving_and_undo(cx: &mut TestAppContext) {
    let path = folder("typing").join("a.txt");
    fs::write(&path, "one\ntwo\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["a.txt"]);
    cx.simulate_input("héllo 🙂");
    cx.simulate_keystrokes("enter");
    assert_eq!(text(&w, cx), "héllo 🙂\none\ntwo\n");
    assert!(w.read_with(cx, |w, _| w.is_modified()));
    cx.simulate_keystrokes("cmd-s");
    cx.run_until_parked();
    assert_eq!(fs::read_to_string(&path).unwrap(), "héllo 🙂\none\ntwo\n");
    assert!(!w.read_with(cx, |w, _| w.is_modified()));
    cx.simulate_keystrokes("cmd-z cmd-z");
    assert_eq!(text(&w, cx), "one\ntwo\n");
    assert!(w.read_with(cx, |w, _| w.is_modified()));
}

#[gpui::test]
fn several_cursors_clipboard_and_indent(cx: &mut TestAppContext) {
    let (w, cx) = start(cx, &[]);
    cx.simulate_input("foo foo foo");
    cx.simulate_keystrokes("cmd-left cmd-d cmd-d cmd-d");
    cx.simulate_input("x");
    assert_eq!(text(&w, cx), "x x x");
    cx.simulate_keystrokes("escape cmd-a cmd-c cmd-right enter cmd-v");
    assert_eq!(text(&w, cx), "x x x\nx x x");
    cx.simulate_keystrokes("cmd-a tab");
    assert_eq!(text(&w, cx), "    x x x\n    x x x");
    cx.simulate_keystrokes("shift-tab cmd-up cmd-x");
    assert_eq!(text(&w, cx), "x x x");
}

#[gpui::test]
fn unsaved_work_is_protected(cx: &mut TestAppContext) {
    let path = folder("protect").join("a.txt");
    fs::write(&path, "mine").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_input("x");
    cx.simulate_keystrokes("cmd-w");
    cx.simulate_prompt_answer("Cancel");
    cx.run_until_parked();
    assert_eq!(text(&w, cx), "xmine");
    // Another program changes the file. Saving must ask first.
    fs::write(&path, "theirs, longer").unwrap();
    cx.simulate_keystrokes("cmd-s");
    cx.run_until_parked();
    assert!(cx.has_pending_prompt());
    cx.simulate_prompt_answer("Cancel");
    cx.run_until_parked();
    assert_eq!(fs::read_to_string(&path).unwrap(), "theirs, longer");
    cx.simulate_keystrokes("cmd-s");
    cx.simulate_prompt_answer("Replace");
    cx.run_until_parked();
    assert_eq!(fs::read_to_string(&path).unwrap(), "xmine");
    cx.simulate_input("y");
    cx.simulate_keystrokes("cmd-q");
    assert!(cx.has_pending_prompt(), "quitting must ask about unsaved changes");
    cx.simulate_prompt_answer("Go Back");
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-w");
    cx.simulate_prompt_answer("Don't Save");
    cx.run_until_parked();
    assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["untitled"]);
    assert_eq!(fs::read_to_string(&path).unwrap(), "xmine");
}

#[gpui::test]
fn keybindings_reload_when_the_file_changes(cx: &mut TestAppContext) {
    alone();
    let (w, cx) = start(cx, &[]);
    cx.simulate_input("abc");
    fs::write(config().join("keybindings.json"), r#"[
        { "keys": "ctrl+super+u", "command": "edit.undo" }, // Sublime style
        { "keys": "cmd-k cmd-9", "command": "select.all" },
        { "keys": "cmd-9", "command": "nope" },
        { "keys": "cmd-k cmd-9", "command": null, "when": "find" },
    ]"#).unwrap();
    cx.executor().advance_clock(Duration::from_secs(1));
    cx.run_until_parked();
    assert!(w.read_with(cx, |w, _| w.message().contains("nope")), "mistakes must be reported");
    cx.simulate_keystrokes("cmd-k cmd-9");
    cx.simulate_input("z");
    assert_eq!(text(&w, cx), "z");
    cx.simulate_keystrokes("ctrl-cmd-u ctrl-cmd-u");
    assert_eq!(text(&w, cx), "");
    // Off in the find box, but still on in the editor.
    cx.simulate_input("abc");
    cx.simulate_keystrokes("cmd-f cmd-k cmd-9 escape");
    assert_eq!(w.read_with(cx, |w, _| w.selected()), [""]);
    cx.simulate_keystrokes("cmd-k cmd-9");
    assert_eq!(w.read_with(cx, |w, _| w.selected()), ["abc"]);
    // Keyboards report shift with a letter outside A to Z as its capital.
    for keys in ["cmd-shift-Ö", "cmd-shift-ö", "cmd-Ö"] {
        fs::write(config().join("keybindings.json"), format!("[{{ \"keys\": \"{keys}\", \"command\": \"edit.undo\" }}]")).unwrap();
        cx.executor().advance_clock(Duration::from_secs(1));
        cx.run_until_parked();
        cx.simulate_keystrokes("cmd-ö");
        assert_eq!(text(&w, cx), "abc", "{keys}");
        cx.simulate_keystrokes("cmd-Ö");
        assert_eq!(text(&w, cx), "", "{keys}");
        cx.simulate_input("abc");
    }
}

const CODE: &str = "struct Point { int width; int height; };\nint area(Point p) { return p.width * p.height; }\nint main() {\n    Point q;\n    \n    return area(q);\n}\n";

#[gpui::test]
fn cpp_errors_completion_and_rename(cx: &mut TestAppContext) {
    let path = folder("cpp").join("main.cpp");
    fs::write(&path, CODE).unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_keystrokes("down down down down cmd-right");
    cx.simulate_input("q.wi");
    wait("completions", &w, cx, |w| w.completions().iter().any(|c| c.contains("width")));
    cx.simulate_keystrokes("enter");
    assert!(text(&w, cx).contains("    q.width\n"), "{}", text(&w, cx));
    wait("the missing semicolon", &w, cx, |w| w.problems().iter().any(|p| p.contains("';'")));
    cx.simulate_input(";");
    wait("the error to clear", &w, cx, |w| !w.problems().iter().any(|p| p.contains("';'")));

    cx.simulate_keystrokes("down cmd-right left left left left f12");
    wait("the definition", &w, cx, |w| w.cursor().line == 1);
    cx.simulate_keystrokes("cmd-k cmd-i");
    wait("hover", &w, cx, |w| w.hover_text().is_some_and(|t| t.contains("area")));
    cx.simulate_keystrokes("escape f2 cmd-backspace");
    cx.simulate_input("size");
    cx.simulate_keystrokes("enter");
    wait("the rename", &w, cx, |w| w.text().contains("int size(Point p)") && w.text().contains("return size(q)"));
    cx.simulate_keystrokes("cmd-z");
    assert!(text(&w, cx).contains("int area(Point p)") && text(&w, cx).contains("return area(q)"));
    cx.simulate_keystrokes("alt-shift-f");
    wait("formatting", &w, cx, |w| w.text().contains("struct Point {\n"));
}

#[gpui::test]
fn definitions_and_renames_reach_other_files(cx: &mut TestAppContext) {
    let folder = folder("files");
    fs::write(folder.join("shape.h"), "#pragma once\nint area(int w, int h);\n").unwrap();
    fs::write(folder.join("main.cpp"), "#include \"shape.h\"\nint x = area(1, 2);\n").unwrap();
    let (w, cx) = start(cx, &[&folder.join("main.cpp")]);
    cx.simulate_keystrokes("down cmd-right left left left left left left left left f12");
    wait("the header", &w, cx, |w| w.tab_names() == ["main.cpp", "shape.h"] && w.cursor().line == 1);
    // clangd only renames across files it has finished indexing, and doesn't say when that is.
    std::thread::sleep(Duration::from_secs(1));
    cx.simulate_keystrokes("ctrl-tab f2 cmd-backspace");
    cx.simulate_input("size");
    cx.simulate_keystrokes("enter");
    wait("the rename here", &w, cx, |w| w.text().contains("size(1, 2)"));
    cx.simulate_keystrokes("ctrl-tab");
    assert!(text(&w, cx).contains("int size(int w"), "{}", text(&w, cx));
}

#[gpui::test]
fn editing_during_a_save_loses_nothing(cx: &mut TestAppContext) {
    let path = folder("during").join("a.txt");
    fs::write(&path, "A").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_input("B");
    // Undo before the save has had a chance to finish.
    w.update_in(cx, |w, window, cx| {
        w.run(&Run(Command::Save), window, cx);
        w.run(&Run(Command::Undo), window, cx);
    });
    cx.run_until_parked();
    assert_eq!(fs::read_to_string(&path).unwrap(), "BA");
    assert_eq!(text(&w, cx), "A");
    assert!(w.read_with(cx, |w, _| w.is_modified()), "closing now would silently lose this text");
    // Saving again while a save runs must end with the newest text on disk.
    w.update_in(cx, |w, window, cx| {
        w.run(&Run(Command::Save), window, cx);
        w.run(&Run(Command::Redo), window, cx);
        w.run(&Run(Command::Save), window, cx);
    });
    cx.run_until_parked();
    assert_eq!(fs::read_to_string(&path).unwrap(), "BA");
    assert!(!w.read_with(cx, |w, _| w.is_modified()));
}

const PYTHON: &str = "class Point:\n    def __init__(self):\n        self.width = 1\n\n\ndef area(p: Point) -> int:\n    return p.width\n\n\nq = Point()\n\nx  =  area( q )\n";

#[gpui::test]
fn python_errors_completion_rename_and_format(cx: &mut TestAppContext) {
    let path = folder("python").join("main.py");
    fs::write(&path, PYTHON).unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_keystrokes("cmd-down up up");
    cx.simulate_input("q.wi");
    wait("completions", &w, cx, |w| w.completions().iter().any(|c| c == "width"));
    cx.simulate_keystrokes("enter");
    assert!(text(&w, cx).contains("\nq.width\n"), "{}", text(&w, cx));
    cx.simulate_input("x");
    wait("an error", &w, cx, |w| w.problems().iter().any(|p| p.contains("widthx")));
    cx.simulate_keystrokes("backspace escape");
    wait("the error to clear", &w, cx, |w| !w.problems().iter().any(|p| p.contains("widthx")));
    cx.simulate_keystrokes("down cmd-right left left left left left left f12");
    wait("the definition", &w, cx, |w| w.cursor().line == 5);
    cx.simulate_keystrokes("f2 cmd-backspace");
    cx.simulate_input("size");
    cx.simulate_keystrokes("enter");
    wait("the rename", &w, cx, |w| w.text().contains("def size(p") && w.text().contains("size( q )"));
    cx.simulate_keystrokes("alt-shift-f");
    wait("formatting", &w, cx, |w| w.text().ends_with("x = size(q)\n"));
}

#[gpui::test]
fn python_completions_of_several_lines_are_indented(cx: &mut TestAppContext) {
    let path = folder("method").join("cache.py");
    fs::write(&path, "class LRUCache:\r\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_keystrokes("cmd-down");
    cx.simulate_input("    def __ini");
    wait("completions", &w, cx, |w| w.completions().first().is_some_and(|c| c == "__init__"));
    cx.simulate_keystrokes("enter");
    assert_eq!(text(&w, cx), "class LRUCache:\r\n    def __init__(self) -> None:\r\n        pass");
}

#[gpui::test]
fn formatting_python_leaves_the_cursors_at_their_code(cx: &mut TestAppContext) {
    let path = folder("cursors").join("a.py");
    fs::write(&path, "seen={}\ndef f(a,b):\n  return a\nx=f(1,2)\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    // At the ends of the first three lines.
    cx.simulate_keystrokes("ctrl-shift-down ctrl-shift-down cmd-right alt-shift-f");
    wait("formatting", &w, cx, |w| w.text().contains("x = f(1, 2)"));
    cx.simulate_input("#");
    assert_eq!(text(&w, cx), "seen = {}#\n\n\ndef f(a, b):#\n    return a#\n\n\nx = f(1, 2)\n");
    cx.simulate_keystrokes("cmd-z cmd-z");
    assert_eq!(text(&w, cx), "seen={}\ndef f(a,b):\n  return a\nx=f(1,2)\n");
}

/// A problem's files as the editor writes them, with this added to its tests.
fn practice(file: &str, own: &str) -> [PathBuf; 2] {
    config();
    let practice = editor::problems::practice_folder();
    fs::create_dir_all(practice.join("tests")).unwrap();
    let given = Path::new(env!("CARGO_MANIFEST_DIR")).join("problems").join(if file.ends_with("py") { "python" } else { "cpp" });
    let tests = format!("tests/test_{file}");
    fs::copy(given.join(file), practice.join(file)).unwrap();
    fs::write(practice.join(&tests), fs::read_to_string(given.join(&tests)).unwrap() + own).unwrap();
    [file, &tests].map(|file| practice.join(file).canonicalize().unwrap())
}

#[gpui::test]
fn formatting_the_line_you_just_typed(cx: &mut TestAppContext) {
    let path = folder("last-line").join("a.py");
    fs::write(&path, "").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_input("x=1");
    cx.simulate_keystrokes("alt-shift-f");
    wait("formatting", &w, cx, |w| w.text() == "x = 1\n");
    cx.simulate_keystrokes("cmd-z cmd-shift-z");
    cx.simulate_input("0");
    assert_eq!(text(&w, cx), "x = 10\n");
    cx.simulate_keystrokes("cmd-a");
    cx.simulate_input("x='hi'  ");
    cx.simulate_keystrokes("alt-shift-f");
    wait("formatting", &w, cx, |w| w.text() == "x = \"hi\"\n");
    cx.simulate_input("+");
    assert_eq!(text(&w, cx), "x = \"hi\"+\n");
}

#[gpui::test]
fn formatting_leaves_what_came_with_a_problem(cx: &mut TestAppContext) {
    for (file, own, formatted) in [
        ("roman_to_integer.py", "\n\ndef test_mine( ):\n  assert roman_to_int('I')==1\n", "\n\ndef test_mine():\n    assert roman_to_int(\"I\") == 1\n"),
        ("roman_to_integer.cpp", "\nvoid test_mine( ) {assert(roman_to_int(\"I\")==1);}\n", "\nvoid test_mine() { assert(roman_to_int(\"I\") == 1); }\n"),
    ] {
        let tests = practice(file, own)[1].clone();
        let given = fs::read_to_string(&tests).unwrap().strip_suffix(own).unwrap().to_string();
        let (w, cx) = start(cx, &[&tests]);
        cx.simulate_keystrokes("alt-shift-f");
        wait("formatting", &w, cx, |w| w.text().ends_with(formatted));
        assert_eq!(text(&w, cx), given.clone() + formatted);
        // Also with something of yours above them.
        let above = if file.ends_with("py") { "import math\n" } else { "#include <cmath>\n" };
        cx.simulate_keystrokes("cmd-z cmd-up");
        cx.simulate_input(above);
        cx.simulate_keystrokes("alt-shift-f");
        wait("formatting again", &w, cx, |w| w.text().ends_with(formatted));
        assert_eq!(text(&w, cx), above.to_string() + &given + formatted);
        // Without one of your own, nothing changes.
        let tests = practice(&file.replace("roman_to_integer", "integer_to_roman"), "")[1].clone();
        w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
        cx.run_until_parked();
        cx.simulate_keystrokes("alt-shift-f");
        wait("the message", &w, cx, |w| w.message().starts_with("These tests came with the problem"));
        assert_eq!(text(&w, cx), fs::read_to_string(&tests).unwrap());
    }
}

#[gpui::test]
fn cpp_answers_are_seen_and_formatted_as_they_should_be(cx: &mut TestAppContext) {
    let own = "\nvoid test_mine() {\n    vector<int> mine = {3, 3};\n    assert(products(mine) == vector<long long>{3, 3});\n    int wrong = misspelt;\n}\n";
    let [answer, tests] = practice("product_of_array_except_self.cpp", own);
    let folder = answer.parent().unwrap();
    // As it was written before.
    fs::write(folder.join(".clangd"), "CompileFlags:\n  Add: [-std=c++20]\nDiagnostics:\n  UnusedIncludes: None\n").unwrap();
    let start_of_file = fs::read_to_string(&answer).unwrap();
    let (w, cx) = start(cx, &[&tests]);
    wait("the only mistake", &w, cx, |w| !w.problems().is_empty());
    let problems = w.read_with(cx, |w, _| w.problems());
    assert!(problems.len() == 1 && problems[0].contains("misspelt"), "{problems:?}");

    w.update_in(cx, |w, window, cx| w.open(answer.clone(), window, cx));
    cx.run_until_parked();
    let body = start_of_file.find("\n    \n}").unwrap() + 5;
    let written = "for(int i=0;i<3;i++){\n    if(i) numbers[i]=0;\n    }\n    return {};";
    w.update_in(cx, |w, window, cx| w.open(answer.clone(), window, cx));
    cx.simulate_keystrokes("cmd-down up up cmd-right");
    for line in written.lines() {
        cx.simulate_input(line.trim());
        cx.simulate_keystrokes("escape enter");
    }
    cx.simulate_keystrokes("alt-shift-f");
    wait("formatting", &w, cx, |w| w.text().contains("i < 3"));
    let text = text(&w, cx);
    assert_eq!(text[..body], start_of_file[..body]);
    assert!(text.contains("\n    for (int i = 0; i < 3; i++) {\n        if (i)\n            numbers[i] = 0;\n    }\n    return {};\n"), "{text}");
}

#[gpui::test]
fn renaming_in_an_answer_leaves_other_answers_alone(cx: &mut TestAppContext) {
    let files = ["maximum_depth_of_binary_tree.cpp", "diameter_of_binary_tree.cpp"].map(|file| practice(file, "")[0].clone());
    for file in &files {
        fs::write(file, fs::read_to_string(file).unwrap() + "\nint height(TreeNode* node) { return node ? 1 + height(node->left) : 0; }\n").unwrap();
    }
    let (w, cx) = start(cx, &[&files[0], &files[1]]);
    cx.simulate_keystrokes("cmd-down up cmd-left alt-right alt-right f2 cmd-backspace");
    cx.simulate_input("deep");
    cx.simulate_keystrokes("enter");
    wait("the rename", &w, cx, |w| w.text().contains("int deep(TreeNode* node) { return node ? 1 + deep(node->left)"));
    assert_eq!(w.read_with(cx, |w, _| w.message().to_string()), "Renamed in this file only");
    cx.simulate_keystrokes("ctrl-tab");
    assert!(text(&w, cx).contains("int height(TreeNode* node)") && !w.read_with(cx, |w, _| w.is_modified()));
}

#[gpui::test]
fn formatting_keeps_windows_line_endings(cx: &mut TestAppContext) {
    let path = folder("crlf").join("main.cpp");
    fs::write(&path, "#include <vector>\r\n#include <map>\r\nint x;\r\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_keystrokes("down cmd-right alt-shift-f");
    wait("formatting", &w, cx, |w| w.text().starts_with("#include <map>"));
    assert_eq!(text(&w, cx), "#include <map>\r\n#include <vector>\r\nint x;\r\n");
    // Nor does the cursor end up inside one.
    cx.simulate_input("//");
    assert_eq!(text(&w, cx).matches("//\r\n").count(), 1, "{:?}", text(&w, cx));
}

/// Pyright doesn't count half of a Windows line ending as a place in the text.
#[gpui::test]
fn python_keeps_up_when_line_endings_change(cx: &mut TestAppContext) {
    let path = folder("endings").join("a.py");
    fs::write(&path, "first = 1\r\nsecond = 2\r\nprint(second)\r\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    let run = |cx: &mut VisualTestContext, command: Command| {
        w.update_in(cx, |w, window, cx| w.run(&Run(command), window, cx));
        cx.run_until_parked();
    };
    for command in [Command::ReplaceAll, Command::ToggleRegex] { run(cx, command); }
    for pattern in ["\\r", "\\r|\\n"] {
        // In the box again, with the old pattern selected.
        run(cx, Command::FindReplace);
        cx.simulate_keystrokes("cmd-a");
        cx.simulate_input(pattern);
        cx.run_until_parked();
        run(cx, Command::ReplaceAll);
        wait("the replacement", &w, cx, |w| !w.text().contains('\r'));
        cx.simulate_keystrokes("escape");
        for undone in [false, true] {
            if undone { run(cx, Command::Undo); } else if pattern != "\\r" { continue; }
            cx.simulate_keystrokes("escape escape cmd-up down down right right right right right right right");
            assert_eq!(w.read_with(cx, |w, _| w.cursor().line), 2);
            cx.simulate_keystrokes("f12");
            wait("the definition", &w, cx, |w| w.cursor().line != 2 || !w.message().is_empty());
            assert_eq!(w.read_with(cx, |w, _| (w.cursor().line, w.cursor().utf16)), (1, 0), "{pattern} {undone}");
        }
    }
}

/// Servers don't look at the disk themselves.
fn come_back(cx: &mut VisualTestContext) {
    cx.deactivate_window();
    cx.run_until_parked();
    cx.update(|window, _| window.activate_window());
    cx.run_until_parked();
}

#[gpui::test]
fn python_finds_files_that_are_added_later(cx: &mut TestAppContext) {
    let folder = folder("added");
    fs::write(folder.join("main.py"), "import helper\nimport other\nprint(helper.one, other.one)\n").unwrap();
    let (w, cx) = start(cx, &[&folder.join("main.py")]);
    let has = |w: &Workspace, what: &str| w.problems().iter().any(|problem| problem.contains(what));
    wait("both errors", &w, cx, |w| has(w, "\"helper\"") && has(w, "\"other\""));
    // Like the answer to a problem, and the tests that come with it.
    fs::create_dir_all(folder.join("tests")).unwrap();
    fs::write(folder.join("late.py"), "one = 1\n").unwrap();
    fs::write(folder.join("tests/test_late.py"), "import late\nprint(late.one, wrong)\n").unwrap();
    for file in ["late.py", "tests/test_late.py"] {
        w.update_in(cx, |w, window, cx| w.open(folder.join(file), window, cx));
        cx.run_until_parked();
    }
    wait("only the real error", &w, cx, |w| has(w, "\"wrong\"") && !has(w, "\"late\""));
    // One that you make here, and one that another program makes meanwhile.
    w.update_in(cx, |w, window, cx| w.open(folder.join("helper.py"), window, cx));
    cx.run_until_parked();
    cx.simulate_input("one = 1");
    cx.simulate_keystrokes("cmd-s ctrl-tab");
    cx.run_until_parked();
    wait("the first file to be found", &w, cx, |w| !has(w, "\"helper\"") && has(w, "\"other\""));
    fs::write(folder.join("other.py"), "one = 1\n").unwrap();
    come_back(cx);
    wait("the second one", &w, cx, |w| w.problems().is_empty());
    // And changes to one that isn't open.
    fs::write(folder.join("other.py"), "two = 22\n").unwrap();
    come_back(cx);
    wait("the change", &w, cx, |w| has(w, "\"one\""));
    fs::remove_file(folder.join("other.py")).unwrap();
    come_back(cx);
    wait("the error to return", &w, cx, |w| has(w, "\"other\""));
}

/// Go to File leaves these folders out.
#[gpui::test]
fn python_finds_files_in_folders_that_are_skipped(cx: &mut TestAppContext) {
    let (w, cx) = start(cx, &[]);
    let has = |w: &Workspace, what: &str| w.problems().iter().any(|problem| problem.contains(what));
    for name in ["build", ".github"] {
        let project = folder(&format!("skipped-{name}"));
        let folder = project.join(name);
        fs::create_dir_all(project.join(".git")).unwrap();
        fs::create_dir_all(&folder).unwrap();
        fs::write(folder.join("main.py"), "import helper\nimport other\nprint(helper.one, other.one)\n").unwrap();
        let open = |cx: &mut VisualTestContext, file: &str| {
            w.update_in(cx, |w, window, cx| w.open(folder.join(file), window, cx));
            cx.run_until_parked();
        };
        open(cx, "main.py");
        wait("both errors", &w, cx, |w| has(w, "\"helper\"") && has(w, "\"other\""));
        open(cx, "helper.py");
        cx.simulate_input("one = 1");
        cx.simulate_keystrokes("cmd-s");
        cx.run_until_parked();
        open(cx, "main.py");
        wait("the first file to be found", &w, cx, |w| !has(w, "\"helper\"") && has(w, "\"other\""));
        fs::write(folder.join("other.py"), "one = 1\n").unwrap();
        // Pyright itself leaves out hidden folders, but for the files that are open.
        come_back(cx);
        wait("the second one", &w, cx, |w| w.problems().is_empty());
    }
    // And one where nothing is open, but that the project's settings name.
    let project = folder("skipped-named");
    fs::write(project.join("pyrightconfig.json"), "{\n  // Made by a script.\n  \"extraPaths\": [\"no\", \".generated\"],\n}\n").unwrap();
    fs::write(project.join("main.py"), "import helper\nprint(helper.one)\n").unwrap();
    w.update_in(cx, |w, window, cx| w.open(project.join("main.py"), window, cx));
    wait("the error", &w, cx, |w| has(w, "\"helper\""));
    fs::create_dir_all(project.join(".generated")).unwrap();
    fs::write(project.join(".generated/helper.py"), "one = 1\n").unwrap();
    come_back(cx);
    wait("the module to be found", &w, cx, |w| w.problems().is_empty());
}

#[gpui::test]
fn closing_during_a_save_waits_and_asks(cx: &mut TestAppContext) {
    let path = folder("closing").join("a.txt");
    fs::write(&path, "A").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_input("B");
    w.update_in(cx, |w, window, cx| {
        for command in [Command::Save, Command::Undo, Command::CloseTab] { w.run(&Run(command), window, cx); }
    });
    cx.run_until_parked();
    assert!(cx.has_pending_prompt(), "the screen shows A but the file has BA");
    cx.simulate_prompt_answer("Cancel");
    cx.run_until_parked();
    assert_eq!(text(&w, cx), "A");
    // With nothing left unsaved, it closes by itself.
    w.update_in(cx, |w, window, cx| {
        for command in [Command::Save, Command::CloseTab] { w.run(&Run(command), window, cx); }
    });
    cx.run_until_parked();
    assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["untitled"]);
    assert_eq!(fs::read_to_string(&path).unwrap(), "A");
}

#[gpui::test]
fn saving_from_the_question_closes_the_tab(cx: &mut TestAppContext) {
    let folder = folder("close-save");
    let path = folder.join("a.txt");
    fs::write(&path, "a").unwrap();
    let (w, cx) = start(cx, &[&path]);
    let close = |cx: &mut VisualTestContext| {
        cx.simulate_keystrokes("cmd-w");
        cx.simulate_prompt_answer("Save");
        cx.run_until_parked();
    };
    let names = |cx: &mut VisualTestContext| w.read_with(cx, |w, _| w.tab_names());
    cx.simulate_input("x");
    close(cx);
    assert_eq!((names(cx), fs::read_to_string(&path).unwrap()), (vec!["untitled".into()], "xa".into()));
    // One without a name stays open if you don't choose one, also after saving it later.
    cx.simulate_input("new");
    close(cx);
    cx.simulate_new_path_selection(|_| None);
    cx.run_until_parked();
    assert_eq!(text(&w, cx), "new");
    cx.simulate_keystrokes("cmd-s");
    cx.simulate_new_path_selection(|_| Some(folder.join("b.txt")));
    cx.run_until_parked();
    assert_eq!(names(cx), ["b.txt"]);
    cx.simulate_keystrokes("cmd-w cmd-n");
    cx.simulate_input("newer");
    close(cx);
    cx.simulate_new_path_selection(|_| Some(folder.join("c.txt")));
    cx.run_until_parked();
    assert_eq!((names(cx), fs::read_to_string(folder.join("c.txt")).unwrap()), (vec!["untitled".into()], "newer".into()));
    // If saving fails, it stays open and says why.
    w.update_in(cx, |w, window, cx| w.open(path.clone(), window, cx));
    cx.run_until_parked();
    cx.simulate_input("y");
    use std::os::unix::fs::PermissionsExt;
    let allow = |mode| fs::set_permissions(&folder, fs::Permissions::from_mode(mode)).unwrap();
    allow(0o500);
    close(cx);
    allow(0o700);
    assert_eq!(text(&w, cx), "yxa");
    assert!(!cx.has_pending_prompt() && w.read_with(cx, |w, _| w.message().starts_with("Couldn't save")), "{}", w.read_with(cx, |w, _| w.message().to_string()));
}

#[gpui::test]
fn zooming_keeps_your_place(cx: &mut TestAppContext) {
    alone();
    let path = folder("zoom").join("a.txt");
    fs::write(&path, (0..500).map(|line| format!("{line}\n")).collect::<String>()).unwrap();
    let (w, cx) = start(cx, &[&path]);
    let first = |cx: &mut VisualTestContext| w.read_with(cx, |w, _| w.first_line());
    let scroll = |lines: f32, cx: &mut VisualTestContext| {
        cx.simulate_event(gpui::ScrollEvent {
            position: gpui::point(gpui::px(300.), gpui::px(200.)),
            delta: gpui::ScrollDelta::Lines(gpui::point(0., -lines / 3.)),
            ..Default::default()
        });
        cx.run_until_parked();
    };
    scroll(200., cx);
    assert_eq!(first(cx), 200);
    cx.simulate_keystrokes("cmd-= cmd-=");
    cx.run_until_parked();
    assert_eq!(first(cx), 200, "what you're reading stays");
    // Also when the change to the file is noticed.
    std::thread::sleep(Duration::from_millis(50));
    cx.executor().advance_clock(Duration::from_secs(2));
    cx.run_until_parked();
    assert_eq!(first(cx), 200);
    cx.simulate_keystrokes("cmd-0");
    cx.run_until_parked();
    assert_eq!(first(cx), 200);
}

#[gpui::test]
fn a_failure_is_found_again_after_an_edit(cx: &mut TestAppContext) {
    let path = folder("moved-failure").join("a.py");
    fs::write(&path, "def half(x):\n    return x // 0\n\ndef test_half():\n    assert half(4) == 2\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_keystrokes("cmd-b");
    wait("the test", &w, cx, |w| !w.tests_running());
    cx.simulate_keystrokes("f4");
    cx.run_until_parked();
    let line = w.read_with(cx, |w, _| w.cursor().line);
    cx.simulate_keystrokes("cmd-up");
    cx.simulate_input("import math\n");
    cx.simulate_keystrokes("f4");
    cx.run_until_parked();
    assert_eq!(w.read_with(cx, |w, _| w.cursor().line), line + 1);
}

#[gpui::test]
fn settings_change_what_you_see(cx: &mut TestAppContext) {
    alone();
    let (w, cx) = start(cx, &[]);
    let read = |name: &str| fs::read_to_string(config().join(name)).unwrap_or_default();
    cx.simulate_keystrokes("cmd-= cmd-,");
    cx.run_until_parked();
    let size = editor::look::look().font_size;
    w.update(cx, |w, cx| w.click_setting("font_size", Some((size + 1.).into()), cx));
    assert_eq!(editor::look::look().font_size, size + 1.);
    assert!(!read("settings.json").contains(&format!("\"font_size\": {}", size + 1.)), "{}", read("settings.json"));
    // Reset goes back to the shared one, and then that's what changes.
    w.update(cx, |w, cx| w.click_setting("font_size", None, cx));
    assert_eq!(editor::look::look().font_size, size - 1.);
    w.update(cx, |w, cx| w.click_setting("font_size", Some(20.into()), cx));
    assert_eq!(editor::look::look().font_size, 20.);
    assert!(read("settings.json").contains("\"font_size\": 20"));
}

#[gpui::test]
fn save_as_never_makes_two_tabs_for_one_file(cx: &mut TestAppContext) {
    let folder = folder("save-as");
    let (a, b) = (folder.join("a.txt"), folder.join("b.txt"));
    fs::write(&a, "A").unwrap();
    fs::write(&b, "B").unwrap();
    std::os::unix::fs::symlink(&b, folder.join("link.txt")).unwrap();
    let (w, cx) = start(cx, &[&a, &b]);
    cx.simulate_keystrokes("ctrl-tab cmd-shift-s");
    let link = folder.join("link.txt");
    cx.simulate_new_path_selection(|_| Some(link));
    cx.run_until_parked();
    assert!(w.read_with(cx, |w, _| w.message().contains("open in another tab")));
    assert_eq!(fs::read_to_string(&b).unwrap(), "B");
    cx.simulate_keystrokes("cmd-shift-s");
    let new = folder.join("c.txt");
    cx.simulate_new_path_selection(|_| Some(new.clone()));
    cx.run_until_parked();
    assert_eq!(fs::read_to_string(folder.join("c.txt")).unwrap(), "A");
    assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["c.txt", "b.txt"]);
}

#[gpui::test]
fn a_warning_stays_while_unsaved_text_cant_be_kept(cx: &mut TestAppContext) {
    use std::os::unix::fs::PermissionsExt;
    let store = folder("full").join("store");
    let (w, cx) = start(cx, &[]);
    w.update_in(cx, |w, window, cx| w.restore(&store, vec![], window, cx));
    cx.run_until_parked();
    let tick = |cx: &mut VisualTestContext, writable: bool| {
        fs::set_permissions(&store, fs::Permissions::from_mode(if writable { 0o700 } else { 0o500 })).unwrap();
        cx.simulate_input("x");
        cx.executor().advance_clock(Duration::from_secs(1));
        cx.run_until_parked();
        cx.simulate_input("y");
        w.read_with(cx, |w, _| w.is_unprotected())
    };
    assert!(!tick(cx, true));
    assert!(tick(cx, false), "and typing doesn't make it go away");
    cx.simulate_keystrokes("cmd-q");
    assert!(cx.has_pending_prompt(), "quitting asks again if text can't be kept");
    cx.simulate_prompt_answer("Go Back");
    cx.run_until_parked();
    assert!(!tick(cx, true), "it's safe again");
}

#[gpui::test]
fn quitting_from_the_dock_keeps_unsaved_text(cx: &mut TestAppContext) {
    let folder = folder("dock");
    let store = folder.join("store");
    // Another editor is running already.
    let other = editor::session::Store::open(&store).unwrap();
    {
        let (w, cx) = start(cx, &[]);
        w.update_in(cx, |w, window, cx| w.restore(&store, vec![], window, cx));
        cx.run_until_parked();
        cx.simulate_input("typed in the second editor");
        // No time for the regular saving, and nothing asks before it ends.
    }
    cx.quit();
    drop(other);
    let (session, problem) = editor::session::Store::open(&store).unwrap().read();
    let text: Vec<String> = session.tabs.iter().filter_map(|tab| Some(tab.unsaved.as_ref()?.to_string())).collect();
    assert_eq!((text, problem), (vec!["typed in the second editor".into()], None));
}

#[gpui::test]
fn quitting_from_the_dock_asks_before_text_is_lost(cx: &mut TestAppContext) {
    use std::os::unix::fs::PermissionsExt;
    let store = folder("dock-full").join("store");
    let (w, cx) = start(cx, &[]);
    let may_quit = |cx: &mut VisualTestContext| cx.cx.update(quit::may_quit);
    cx.simulate_input("typed while it starts");
    w.update_in(cx, |w, window, cx| w.restore(&store, vec![], window, cx));
    assert!(!may_quit(cx) && cx.has_pending_prompt(), "nothing can be kept yet");
    cx.simulate_prompt_answer("Go Back");
    cx.run_until_parked();
    assert!(may_quit(cx) && !cx.has_pending_prompt(), "it comes back, so there's nothing to ask");
    fs::set_permissions(&store, fs::Permissions::from_mode(0o500)).unwrap();
    cx.simulate_input("more");
    // Minimised. Nobody would see the question there.
    cx.deactivate_window();
    for _ in 0..2 { assert!(!may_quit(cx)); }
    assert!(cx.cx.update(|cx| cx.active_window().is_some()));
    cx.simulate_prompt_answer("Go Back");
    cx.run_until_parked();
    assert!(!cx.has_pending_prompt(), "it asks once at a time");
    assert!(!may_quit(cx));
    cx.simulate_prompt_answer("Discard Changes");
    cx.run_until_parked();
    assert!(cx.cx.update(|cx| cx.windows().is_empty()) && may_quit(cx));
    fs::set_permissions(&store, fs::Permissions::from_mode(0o700)).unwrap();
}

#[gpui::test]
fn quit_works_while_the_window_is_minimised(cx: &mut TestAppContext) {
    let (_w, cx) = start(cx, &[]);
    cx.cx.update(quit::watch);
    cx.update(|window, _| window.activate_window());
    let works = |cx: &mut VisualTestContext| cx.cx.update(|cx| (cx.is_action_available(&QuitEditor), cx.is_action_available(&Run(Command::Paste))));
    assert_eq!(works(cx), (true, true));
    cx.deactivate_window();
    // Pasting would go to the file behind the system's save dialog, which looks the same from here.
    assert_eq!(works(cx), (true, false));
}

/// Lets background searches and parsing finish.
fn settle(w: &Entity<Workspace>, cx: &mut VisualTestContext) {
    wait("background work", w, cx, |w| w.is_settled());
}

#[gpui::test]
fn finding_and_stepping_through_matches(cx: &mut TestAppContext) {
    let path = folder("find").join("a.txt");
    fs::write(&path, "one two\nTwo one\ntwo\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_keystrokes("cmd-f");
    cx.simulate_input("two");
    settle(&w, cx);
    let at = |w: &Entity<Workspace>, cx: &mut VisualTestContext| w.read_with(cx, |w, _| (w.match_count(), w.cursor().line, w.selected()));
    assert_eq!(at(&w, cx), (3, 0, vec!["two".into()]));
    assert_eq!(text(&w, cx), "one two\nTwo one\ntwo\n", "typing must go to the find box");
    cx.simulate_keystrokes("enter");
    assert_eq!(at(&w, cx).1, 1);
    cx.simulate_keystrokes("enter enter");
    assert_eq!(at(&w, cx).1, 0, "wraps around");
    cx.simulate_keystrokes("shift-enter");
    assert_eq!(at(&w, cx).1, 2, "and backwards");
    cx.simulate_keystrokes("cmd-alt-c");
    settle(&w, cx);
    assert_eq!(at(&w, cx).0, 2);
    // Find next still works after closing, in the edited text.
    cx.simulate_keystrokes("escape cmd-up");
    cx.simulate_input("two ");
    cx.simulate_keystrokes("f3");
    settle(&w, cx);
    assert_eq!(at(&w, cx), (3, 0, vec!["two".into()]));
    assert_eq!(w.read_with(cx, |w, _| w.cursor().utf16), 11);
    cx.simulate_keystrokes("cmd-f alt-enter");
    cx.simulate_input("2");
    assert_eq!(text(&w, cx), "2 one 2\nTwo one\n2\n");
}

#[gpui::test]
fn replacing_one_and_all(cx: &mut TestAppContext) {
    let (w, cx) = start(cx, &[]);
    cx.simulate_input("a1 b2 c3 d4");
    cx.simulate_keystrokes("cmd-up cmd-alt-f cmd-alt-r");
    cx.simulate_input("(\\w)(\\d)");
    settle(&w, cx);
    cx.simulate_keystrokes("tab");
    cx.simulate_input("$2$1");
    cx.simulate_keystrokes("enter");
    settle(&w, cx);
    assert_eq!(text(&w, cx), "1a b2 c3 d4");
    assert_eq!(w.read_with(cx, |w, _| w.selected()), ["b2"], "moves on to the next match");
    cx.simulate_keystrokes("cmd-alt-enter");
    settle(&w, cx);
    assert_eq!(text(&w, cx), "1a 2b 3c 4d");
    cx.simulate_keystrokes("escape cmd-z");
    assert_eq!(text(&w, cx), "1a b2 c3 d4", "replacing all is one undo step");
    // A mistake in a pattern is explained, and never changes anything.
    cx.simulate_keystrokes("cmd-right cmd-alt-f");
    cx.simulate_input("(");
    settle(&w, cx);
    cx.simulate_keystrokes("cmd-alt-enter");
    settle(&w, cx);
    assert_eq!(text(&w, cx), "1a b2 c3 d4");
    assert!(w.read_with(cx, |w, _| w.message().contains("unclosed")), "{:?}", w.read_with(cx, |w, _| w.message().to_string()));
}

#[gpui::test]
fn colours_follow_edits(cx: &mut TestAppContext) {
    use editor_syntax::Style;
    let path = folder("colours").join("a.py");
    fs::write(&path, "def area():\n    return 1\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    wait("colours", &w, cx, |w| w.style_at(0) == Some(Style::Keyword) && w.style_at(4) == Some(Style::Function));
    cx.simulate_input("# ");
    wait("a comment", &w, cx, |w| w.style_at(0) == Some(Style::Comment) && w.style_at(8) == Some(Style::Comment));
    cx.simulate_keystrokes("cmd-z");
    wait("code again", &w, cx, |w| w.style_at(0) == Some(Style::Keyword));
}

#[gpui::test]
fn running_tests_with_one_key(cx: &mut TestAppContext) {
    let folder = folder("run");
    let path = folder.join("solution.py");
    fs::write(&path, "def add(a, b):\n    return a - b\n\ndef test_zero():\n    assert add(0, 0) == 0\n\ndef test_add():\n    assert add(1, 2) == 3\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    cx.simulate_keystrokes("cmd-b");
    wait("the first run", &w, cx, |w| !w.tests_running());
    assert_eq!(w.read_with(cx, |w, _| w.test_summary()), "1 failed, 1 passed");
    let sides = w.read_with(cx, |w, _| w.test_results()[0].sides.clone());
    assert_eq!(sides, Some(("-1".into(), "3".into())));
    cx.simulate_keystrokes("f4");
    assert_eq!(w.read_with(cx, |w, _| (w.cursor().line, w.cursor().utf16)), (7, 4));
    // Unsaved changes are saved and used.
    cx.simulate_keystrokes("cmd-up down cmd-right left left backspace");
    cx.simulate_input("+");
    assert!(text(&w, cx).contains("a +"), "{}", text(&w, cx));
    cx.simulate_keystrokes("cmd-b");
    wait("the second run", &w, cx, |w| !w.tests_running());
    assert_eq!(w.read_with(cx, |w, _| w.test_summary()), "2 passed");
    assert!(fs::read_to_string(&path).unwrap().contains("a +"));

    let path = folder.join("solution.cpp");
    fs::write(&path, "#include <cassert>\nvoid test_a() { assert(1 + 1 == 3); }\nvoid test_b() { while (true) {} }\n").unwrap();
    w.update_in(cx, |w, window, cx| w.open(path, window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-b");
    wait("the first C++ result", &w, cx, |w| w.test_results().len() == 1);
    cx.simulate_keystrokes("cmd-.");
    wait("stopping", &w, cx, |w| !w.tests_running());
    assert_eq!(w.read_with(cx, |w, _| w.test_summary()), "1 failed");
}

#[gpui::test]
fn changing_shortcuts_on_the_screen(cx: &mut TestAppContext) {
    alone();
    let (w, cx) = start(cx, &[]);
    cx.simulate_input("abc");
    cx.simulate_keystrokes("cmd-k cmd-s");
    cx.simulate_input("move page");
    let lines = |w: &Entity<Workspace>, cx: &mut VisualTestContext| w.read_with(cx, |w, _| w.shortcut_lines());
    assert_eq!(lines(&w, cx), [("Move: Page up".into(), "Page Up".into()), ("Move: Page down".into(), "Page Down".into())]);
    assert_eq!(text(&w, cx), "abc", "typing must go to the search box");
    // Keys being recorded must not do anything: cmd-z would undo and "q" would be typed.
    cx.simulate_keystrokes("down enter");
    assert!(w.read_with(cx, |w, _| w.is_recording_shortcut()));
    // What a Turkish keyboard sends for ⌃⇧ı can't be written down. Saving it as ⌃I would be another one.
    let odd = gpui::Keystroke { modifiers: gpui::Modifiers { control: true, ..Default::default() }, key: "I".into(), key_char: None };
    cx.update(|window, cx| window.dispatch_keystroke(odd, cx));
    cx.simulate_keystrokes("enter");
    assert!(w.read_with(cx, |w, _| w.is_recording_shortcut()) && !config().join("keybindings.json").exists());
    cx.simulate_keystrokes("q cmd-z backspace cmd-shift-9 enter");
    assert_eq!(text(&w, cx), "abc");
    assert_eq!(lines(&w, cx)[1].1, "⌘(");
    let file = fs::read_to_string(config().join("keybindings.json")).unwrap();
    assert!(file.contains("\"cmd-(\", \"command\": \"move.page_down\"") && file.contains("// Your keybindings"), "{file}");
    // Escape cancels recording, then clears the search, then closes the screen.
    cx.simulate_keystrokes("enter cmd-1 escape escape");
    assert!(lines(&w, cx).len() > 60);
    cx.simulate_keystrokes("escape");
    assert!(lines(&w, cx).is_empty());
    cx.simulate_input("d");
    assert_eq!(text(&w, cx), "abcd");
}

/// Changes files that all tests share, so it does everything in turn, in one test.
#[gpui::test]
fn settings_themes_and_sync_between_two_machines(cx: &mut TestAppContext) {
    use editor::{look::{self, Layer, look}, synced::SettingsFolder};
    use editor_sync::{Remote, Store, Sync, Unknown, Values};
    use serde_json::json;
    alone();
    let (w, cx) = start(cx, &[]);
    let tick = |cx: &mut VisualTestContext| { cx.executor().advance_clock(Duration::from_secs(1)); cx.run_until_parked(); };

    // Settings apply as soon as the file is saved, and this machine's own ones win.
    fs::write(config().join("settings.json"), "{\n  \"font_size\": 20, // big\n  \"theme\": \"Paper\"\n}\n").unwrap();
    fs::write(config().join("this-machine.json"), "{ \"tab_size\": 2, \"theme\": \"Midnight\" }").unwrap();
    tick(cx);
    assert_eq!((look().font_size, look().tab.len(), look().theme.background), (20., 2, 0));
    fs::write(config().join("settings.json"), "{ \"font_size\": 900 }").unwrap();
    tick(cx);
    assert!(w.read_with(cx, |w, _| w.message().contains("font_size can't be 900")));
    assert_eq!(look().font_size, 14.);
    fs::write(config().join("settings.json"), "{\n  \"font_size\": 20 // big\n}\n").unwrap();

    // Zooming changes a file that's open here at once.
    w.update_in(cx, |w, window, cx| w.open(config().join("this-machine.json"), window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-=");
    assert!(text(&w, cx).contains("\"font_size\": 15") && !w.read_with(cx, |w, _| w.is_modified()), "{}", text(&w, cx));
    cx.simulate_input(" ");
    tick(cx);
    cx.simulate_keystrokes("cmd-s");
    cx.run_until_parked();
    assert!(!cx.has_pending_prompt() && !w.read_with(cx, |w, _| w.is_modified()));
    cx.simulate_keystrokes("cmd-0 cmd-w");

    // Another machine has settings of its own.
    let folder = folder("two-machines");
    let git = |args: &[&str]| assert!(std::process::Command::new("git").current_dir(&folder).args(args).status().unwrap().success());
    git(&["init", "--quiet", "--bare", "server"]);
    let remote = Remote::new(folder.join("server").to_str().unwrap(), None, std::env::var_os("PATH").unwrap()).unwrap();
    struct Other(Values);
    impl Store for Other {
        fn read(&mut self) -> Result<(Values, Vec<Unknown>), editor_sync::Error> { Ok((self.0.clone(), vec![])) }
        fn apply(&mut self, changes: &Values, _: &Values, _: &dyn Fn(&str) -> bool) -> Result<(), editor_sync::Error> {
            for (name, value) in changes { if value.is_null() { self.0.remove(name); } else { self.0.insert(name.clone(), value.clone()); } }
            Ok(())
        }
    }
    let other = Sync::new(folder.join("other"), "other");
    let mut values = Other([
        ("settings/line_height", json!(2)), ("settings/unknown", json!(1)), ("keys/mac//cmd-u", json!("edit.undo")),
        ("keys/mac//cmd-d", json!(false)), ("keys/mac//cmd-7", json!("no.such")), ("themes/../../evil", json!("{}")),
        ("themes/Evil", json!("{}")), ("themes/odd", json!({ "text": 1 })),
        ("themes/sea", json!("{ \"colors\": { \"background\": \"#001122\" } }")),
        ("themes/sand", json!("{ \"colors\": { \"background\": \"#112233\" } }")),
    ].into_iter().map(|(name, value)| (name.to_string(), value)).collect());
    other.run(&remote, &mut values, &|| true).unwrap();
    // This one has another theme with the same name.
    fs::create_dir_all(config().join("themes")).unwrap();
    for name in ["Sea.json", "Sand.json"] { fs::write(config().join("themes").join(name), "{ \"colors\": { \"background\": \"#334455\" } } // mine").unwrap(); }

    w.update(cx, |w, cx| w.sync_with(remote.address().to_string(), cx));
    wait("the first sync", &w, cx, |w| !w.is_syncing());
    assert_eq!(w.read_with(cx, |w, _| w.sync_summary()), "Synced just now");
    let settings = fs::read_to_string(config().join("settings.json")).unwrap();
    assert!(settings.contains("\"font_size\": 20") && settings.contains("// big") && settings.contains("\"line_height\": 2"), "{settings}");
    assert!(!settings.contains("unknown"));
    assert!(config().join("themes/Sea.json").is_file() && !config().join("evil.json").exists() && !config().join("../evil.json").exists());
    let theme = |name: &str| fs::read_to_string(config().join("themes").join(name)).unwrap();
    assert!(theme("Sea.json").contains("#001122") && theme("Sand.json").contains("#112233") && theme("Sand 2.json").contains("#334455"));
    assert!(!config().join("themes/Sea 2.json").exists(), "one copy of the same theme is enough");
    // The new shortcut works at once.
    tick(cx);
    cx.simulate_input("abc");
    cx.simulate_keystrokes("cmd-u");
    assert_eq!(text(&w, cx), "");

    // A change here reaches the other machine, but not this machine's own settings.
    look::change("theme", Some(&json!("Sea")), Layer::Everywhere).unwrap();
    look::change("theme", None, Layer::ThisMachine).unwrap();
    tick(cx);
    assert_eq!(look().theme.background, 0x001122);
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the second sync", &w, cx, |w| !w.is_syncing());
    other.run(&remote, &mut values, &|| true).unwrap();
    assert_eq!((&values.0["settings/theme"], &values.0["settings/font_size"], &values.0["settings/unknown"]), (&json!("Sea"), &json!(20), &json!(1)));
    assert!(!values.0.contains_key("settings/tab_size"));
    assert!(values.0["themes/sand 2"].as_str().unwrap().contains("// mine"));

    // Without a connection, a change still counts from when you made it.
    let font_size = || SettingsFolder::default().read().unwrap().0["settings/font_size"].clone();
    look::change("font_size", Some(&json!(30)), Layer::Everywhere).unwrap();
    fs::rename(folder.join("server"), folder.join("away")).unwrap();
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the offline sync", &w, cx, |w| !w.is_syncing());
    assert_eq!(font_size(), 30);
    std::thread::sleep(Duration::from_millis(20));
    fs::rename(folder.join("away"), folder.join("server")).unwrap();
    values.0.insert("settings/font_size".into(), json!(25));
    other.run(&remote, &mut values, &|| true).unwrap();
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the sync after that", &w, cx, |w| !w.is_syncing());
    assert_eq!(font_size(), 25);

    // Taking a change back is a change too, even if it's only a moment later.
    std::thread::sleep(Duration::from_millis(20));
    values.0.insert("settings/font_size".into(), json!(35));
    other.run(&remote, &mut values, &|| true).unwrap();
    w.update_in(cx, |w, window, cx| w.open(config().join("settings.json"), window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-f");
    cx.simulate_input("25");
    cx.simulate_keystrokes("escape");
    cx.simulate_input("16");
    cx.simulate_keystrokes("cmd-s");
    cx.run_until_parked();
    assert_eq!(font_size(), 16);
    cx.simulate_keystrokes("cmd-z cmd-z cmd-s");
    cx.run_until_parked();
    assert_eq!(font_size(), 25);
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the sync after taking it back", &w, cx, |w| !w.is_syncing());
    assert_eq!(font_size(), 25);
    // Also while another file has a mistake in it, which stops syncing.
    let keys = config().join("keybindings.json");
    let good = fs::read_to_string(&keys).unwrap();
    fs::write(&keys, "[ oops").unwrap();
    std::thread::sleep(Duration::from_millis(20));
    values.0.insert("settings/font_size".into(), json!(36));
    other.run(&remote, &mut values, &|| true).unwrap();
    for (keystrokes, text) in [("cmd-shift-z cmd-shift-z cmd-s", "16"), ("cmd-z cmd-z cmd-s", "25")] {
        cx.simulate_keystrokes(keystrokes);
        cx.run_until_parked();
        assert!(fs::read_to_string(config().join("settings.json")).unwrap().contains(text));
    }
    fs::write(&keys, good).unwrap();
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the sync after the mistake", &w, cx, |w| !w.is_syncing());
    assert_eq!(font_size(), 25);
    cx.simulate_keystrokes("cmd-w");

    // And a shortcut that you remove and add again on its screen.
    let f9 = |other: &Other| other.0.get("keys/mac//f9").cloned().unwrap_or_default();
    let set = |w: &Entity<Workspace>, cx: &mut VisualTestContext, change| {
        w.update(cx, |w, cx| w.change_shortcut(change, cx));
        cx.run_until_parked();
    };
    let save = Command::named("file.save").unwrap();
    set(&w, cx, keymap::Change::Set { command: save, old: None, keys: "f9".into() });
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the sync of a shortcut", &w, cx, |w| !w.is_syncing());
    other.run(&remote, &mut values, &|| true).unwrap();
    assert_eq!(f9(&values), json!("file.save"));
    values.0.remove("keys/mac//f9");
    other.run(&remote, &mut values, &|| true).unwrap();
    let good = fs::read_to_string(config().join("settings.json")).unwrap();
    // A mistake in another file, or in another entry of the same one.
    fs::write(config().join("settings.json"), "{ oops").unwrap();
    let keys = config().join("keybindings.json");
    let mistake = "{ \"keys\": \"f8\", \"command\": \"no.such\" },";
    fs::write(&keys, fs::read_to_string(&keys).unwrap().replacen("[\n", &format!("[\n{mistake}\n"), 1)).unwrap();
    assert!(fs::read_to_string(&keys).unwrap().contains(mistake));
    std::thread::sleep(Duration::from_millis(20));
    let mine = keymap::shortcuts().into_iter().find(|shortcut| shortcut.keys == "f9").unwrap();
    set(&w, cx, keymap::Change::Remove(mine));
    set(&w, cx, keymap::Change::Set { command: save, old: None, keys: "f9".into() });
    fs::write(config().join("settings.json"), good).unwrap();
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the paused sync of a shortcut", &w, cx, |w| !w.is_syncing());
    assert!(w.read_with(cx, |w, _| w.sync_summary().contains("paused until keybindings.json is fixed")));
    fs::write(&keys, fs::read_to_string(&keys).unwrap().replace(mistake, "")).unwrap();
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the sync of a shortcut that's back", &w, cx, |w| !w.is_syncing());
    other.run(&remote, &mut values, &|| true).unwrap();
    assert_eq!(f9(&values), json!("file.save"));

    // The same on the settings screen, where changes can be faster than reading the files.
    let screen = |w: &Entity<Workspace>, cx: &mut VisualTestContext, sizes: &[i64]| w.update(cx, |w, cx| for size in sizes { w.set_shared_setting("font_size", json!(size), cx).unwrap(); });
    std::thread::sleep(Duration::from_millis(20));
    values.0.insert("settings/font_size".into(), json!(40));
    other.run(&remote, &mut values, &|| true).unwrap();
    screen(&w, cx, &[17, 25]);
    cx.run_until_parked();
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the sync after the settings screen", &w, cx, |w| !w.is_syncing());
    assert_eq!(font_size(), 25);

    // Saving anything else has nothing to do with it, even while a sync is busy.
    let lock = fs::File::create(PathBuf::from(std::env::var_os("EDITOR_DATA_DIR").unwrap()).join("sync/changes.lock")).unwrap();
    lock.lock().unwrap();
    let data = folder.join("data.json");
    fs::write(&data, "[1]").unwrap();
    w.update_in(cx, |w, window, cx| w.open(data.clone(), window, cx));
    cx.run_until_parked();
    cx.simulate_input(" ");
    cx.simulate_keystrokes("cmd-s");
    cx.run_until_parked();
    assert_eq!((fs::read_to_string(&data).unwrap().as_str(), w.read_with(cx, |w, _| w.is_modified())), (" [1]", false));
    cx.simulate_keystrokes("cmd-w");
    lock.unlock().unwrap();

    // A sync leaves everything alone that you're changing at that moment.
    let before = SettingsFolder::default().read().unwrap().0;
    let theirs = before["themes/sea"].as_str().unwrap().replace("#001122", "#221100");
    let incoming: Values = [("settings/font_size", json!(33)), ("keys/mac//f9", json!("edit.undo")), ("themes/sea", json!(theirs)), ("themes/sand 2", json!(null))]
        .into_iter().map(|(name, value)| (name.to_string(), value)).collect();
    SettingsFolder::default().apply(&incoming, &before, &|name| incoming.contains_key(name)).unwrap();
    assert_eq!(SettingsFolder::default().read().unwrap().0, before);
    SettingsFolder::default().apply(&incoming, &before, &|_| false).unwrap();
    let after = SettingsFolder::default().read().unwrap().0;
    assert!(incoming.iter().all(|(name, value)| after.get(name).unwrap_or(&json!(null)) == value), "{after:?}");
    let back = incoming.keys().map(|name| (name.clone(), before[name].clone())).collect();
    SettingsFolder::default().apply(&back, &after, &|_| false).unwrap();
    assert_eq!(SettingsFolder::default().read().unwrap().0, before);

    // When something was changed is about the text that was read, not about what's there now.
    let mut read = SettingsFolder::default();
    let settings_text = fs::read_to_string(config().join("settings.json")).unwrap();
    let names = ["settings/font_size", "keys/mac//f9", "themes/sea", "themes/gone"];
    read.read().unwrap();
    let times = names.map(|name| read.changed_at(name).unwrap());
    std::thread::sleep(Duration::from_millis(20));
    for name in ["settings.json", "keybindings.json", "themes/Sea.json", "themes/Sand.json"] {
        let path = config().join(name);
        fs::write(path.with_extension("tmp"), fs::read(&path).unwrap()).unwrap();
        fs::rename(path.with_extension("tmp"), &path).unwrap();
    }
    assert_eq!(names.map(|name| read.changed_at(name).unwrap()), times);
    read.read().unwrap();
    assert!(names.into_iter().zip(times).all(|(name, time)| read.changed_at(name).unwrap() > time));
    assert_eq!(fs::read_to_string(config().join("settings.json")).unwrap(), settings_text);

    // A change that couldn't be saved isn't one.
    values.0.insert("settings/font_size".into(), json!(41));
    other.run(&remote, &mut values, &|| true).unwrap();
    let settings_file = config().join("settings.json");
    let mode = |mode: u32| fs::set_permissions(&settings_file, std::os::unix::fs::PermissionsExt::from_mode(mode)).unwrap();
    mode(0o444);
    w.update(cx, |w, cx| w.set_shared_setting("font_size", json!(18), cx)).unwrap_err();
    mode(0o644);
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the sync after a failed change", &w, cx, |w| !w.is_syncing());
    assert_eq!(font_size(), 41);

    // A mistake in a file pauses sync, and removes nothing anywhere.
    fs::write(config().join("settings.json"), "{ \"font_size\": 20, oops").unwrap();
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the paused sync", &w, cx, |w| !w.is_syncing());
    assert!(w.read_with(cx, |w, _| w.sync_summary().contains("paused until settings.json is fixed")));
    // The whole folder disappearing brings everything back.
    for name in ["keybindings.json", "settings.json", "themes/Sea.json", "themes/Sand.json", "themes/Sand 2.json"] { fs::remove_file(config().join(name)).unwrap(); }
    fs::remove_dir(config().join("themes")).unwrap();
    w.update(cx, |w, cx| w.sync_now(cx));
    wait("the restoring sync", &w, cx, |w| !w.is_syncing());
    let (values, _) = SettingsFolder::default().read().unwrap();
    assert_eq!((&values["settings/font_size"], &values["settings/theme"], &values["keys/mac//cmd-d"]), (&json!(41), &json!("Sea"), &json!(false)));
    assert!(values["themes/sea"].as_str().unwrap().contains("#001122"));
    assert!(!config().join("themes/Evil.json").exists() && !config().join("themes/Odd.json").exists());
    // Not being able to look in the folder must not look like having no themes.
    use std::os::unix::fs::PermissionsExt;
    let themes = config().join("themes");
    fs::set_permissions(&themes, fs::Permissions::from_mode(0o111)).unwrap();
    let unreadable = SettingsFolder::default().read().is_err();
    fs::set_permissions(&themes, fs::Permissions::from_mode(0o755)).unwrap();
    assert!(unreadable);

    w.update(cx, |w, _| w.stop_sync());
    assert_eq!(w.read_with(cx, |w, _| w.sync_summary()), "Sync is off");

    // Something that can't be read, such as a pipe that nobody writes to, doesn't stop the window.
    let settings = config().join("settings.json");
    fs::remove_file(&settings).unwrap();
    assert!(std::process::Command::new("/usr/bin/mkfifo").arg(&settings).status().unwrap().success());
    tick(cx);
    assert!(w.read_with(cx, |w, _| w.message().contains("it isn't a file")), "{}", w.read_with(cx, |w, _| w.message().to_string()));
    cx.simulate_input("still here");
    assert_eq!(text(&w, cx), "still here");

    // Closing the window right after a change, which is also how quitting begins, keeps a note of it.
    fs::remove_file(&settings).unwrap();
    w.update(cx, |w, cx| w.sync_with(remote.address().to_string(), cx));
    wait("the last sync", &w, cx, |w| !w.is_syncing());
    let notes = || fs::read_dir(PathBuf::from(std::env::var_os("EDITOR_DATA_DIR").unwrap()).join("sync")).unwrap()
        .filter(|entry| entry.as_ref().unwrap().file_name().to_string_lossy().starts_with("notes-")).count();
    assert_eq!(notes(), 0);
    w.update(cx, |w, cx| w.set_shared_setting("font_size", json!(17), cx)).unwrap();
    cx.update(|window, _| window.remove_window());
    drop(w);
    cx.cx.update(|_| ());
    assert_eq!(notes(), 1);
}

/// When it was removed is only known from the folder, so that has to be from after it.
#[gpui::test]
fn a_theme_removed_while_reading_has_the_right_time(_: &mut TestAppContext) {
    use editor::synced::read_themes;
    alone();
    let themes = config().join("themes");
    let _ = fs::remove_dir_all(&themes);
    assert!(read_themes(&mut || ()).unwrap().is_none());
    fs::create_dir_all(&themes).unwrap();
    for name in ["One", "Two"] { fs::write(themes.join(format!("{name}.json")), "{}").unwrap(); }
    std::thread::sleep(Duration::from_millis(20));
    let before = std::time::SystemTime::now();
    let mut looks = 0;
    let editor::synced::Themes { values, times, .. } = read_themes(&mut || {
        looks += 1;
        if looks == 1 { fs::remove_file(themes.join("Two.json")).unwrap(); }
    }).unwrap().unwrap();
    assert_eq!(values.keys().collect::<Vec<_>>(), ["themes/one"]);
    assert!(times["themes/"] > before - Duration::from_millis(5) && times["themes/one"] < before && !times.contains_key("themes/two"));
    // It never waits forever.
    let mut i = 0;
    assert!(read_themes(&mut || { i += 1; fs::write(themes.join(format!("more-{i}.txt")), "").unwrap(); }).is_err());
    fs::remove_dir_all(&themes).unwrap();
}

/// Sync waits until a mistake is fixed, but what else you did in that file counts from when you did it.
#[gpui::test]
fn a_mistake_doesnt_make_other_changes_newer(_: &mut TestAppContext) {
    use editor::synced::SettingsFolder;
    use editor_sync::{Remote, Store, Sync, Unknown, Values};
    use serde_json::json;
    struct Other(Values);
    impl Store for Other {
        fn read(&mut self) -> Result<(Values, Vec<Unknown>), editor_sync::Error> { Ok((self.0.clone(), vec![])) }
        fn apply(&mut self, changes: &Values, _: &Values, _: &dyn Fn(&str) -> bool) -> Result<(), editor_sync::Error> {
            for (name, value) in changes { if value.is_null() { self.0.remove(name); } else { self.0.insert(name.clone(), value.clone()); } }
            Ok(())
        }
    }
    alone();
    let themes = config().join("themes");
    let key = |keys: &str, command: &str| format!("{{ \"keys\": \"{keys}\", \"command\": \"{command}\" }}");
    let good = [
        ("settings.json", "{ \"font_size\": 14, \"tab_size\": 4 }".to_string()),
        ("keybindings.json", format!("[{}, {}]", key("cmd-7", "edit.undo"), key("cmd-8", "edit.undo"))),
        ("themes/One.json", "{}".to_string()),
        ("themes/Two.json", "{}".to_string()),
    ];
    let one = "{ \"colors\": { \"background\": \"#000001\" } }";
    // In each, one good change and one mistake.
    let mistakes = [
        ("settings.json", "{ \"font_size\": 16, \"tab_size\": 0 }".to_string(), "settings/font_size", json!(20)),
        ("keybindings.json", format!("[{}, {}]", key("cmd-7", "edit.redo"), key("cmd-8", "no such")), "keys/mac//cmd-7", json!("edit.copy")),
        // The mistake is in F1, and F10 was removed.
        ("keybindings.json", format!("[{}, {}]", key("cmd-7", "edit.undo"), key("f1", "no such")), "keys/mac//f10", json!("edit.copy")),
        // The same with one that ends like the start of a name.
        ("keybindings.json", format!("[{}, {}]", key("cmd-7", "edit.undo"), key("cmd-/", "no such")), "keys/mac//cmd-/ cmd-s", json!("edit.copy")),
        ("themes/Two.json", "{ oops".to_string(), "themes/one", json!("{ \"colors\": { \"background\": \"#000002\" } }")),
    ];
    for (i, (file, broken, name, theirs)) in mistakes.into_iter().enumerate() {
        for theirs_later in [true, false] {
            let _ = fs::remove_dir_all(&themes);
            fs::create_dir_all(&themes).unwrap();
            for (file, text) in &good { fs::write(config().join(file), text).unwrap(); }
            let removed = i == 2 || i == 3;
            let (wrong, gone) = if i == 2 { ("f1", "f10") } else { ("cmd-/", "cmd-/ cmd-s") };
            if removed { fs::write(config().join(file), format!("[{}, {}, {}]", key("cmd-7", "edit.undo"), key(wrong, "edit.undo"), key(gone, "edit.undo"))).unwrap(); }
            let folder = folder(&format!("mistake-{i}-{theirs_later}"));
            assert!(std::process::Command::new("git").current_dir(&folder).args(["init", "--quiet", "--bare", "server"]).status().unwrap().success());
            let remote = Remote::new(folder.join("server").to_str().unwrap(), None, std::env::var_os("PATH").unwrap()).unwrap();
            let (here, there) = (Sync::new(folder.join("here"), "here"), Sync::new(folder.join("there"), "there"));
            let mut other = Other(Values::new());
            here.run(&remote, &mut SettingsFolder::default(), &|| true).unwrap();
            there.run(&remote, &mut other, &|| true).unwrap();
            let pause = || std::thread::sleep(Duration::from_millis(30));
            let mut change_there = || {
                pause();
                other.0.insert(name.into(), theirs.clone());
                there.run(&remote, &mut other, &|| true).unwrap();
                pause();
            };
            if !theirs_later { change_there(); }
            if i == 4 { fs::write(themes.join("One.json"), one).unwrap(); }
            fs::write(config().join(file), &broken).unwrap();
            let problem = here.notice(&mut SettingsFolder::default()).unwrap_err();
            assert!(problem.0.contains("paused until"), "{}", problem.0);
            if theirs_later { change_there(); }
            // Only the mistake is fixed.
            let fixed = if i == 0 { broken.replace("0 }", "4 }") } else if i <= 3 { broken.replace("no such", "edit.undo") } else { "{}".into() };
            fs::write(config().join(file), &fixed).unwrap();
            let mine = SettingsFolder::default().read().unwrap().0;
            here.run(&remote, &mut SettingsFolder::default(), &|| true).unwrap();
            let after = SettingsFolder::default().read().unwrap().0;
            assert_ne!(mine.get(name), Some(&theirs));
            assert_eq!(after.get(name), if theirs_later { Some(&theirs) } else { mine.get(name) }, "{name} {theirs_later}");
            // And nothing else was taken for removed.
            assert_eq!(after.len(), if removed && theirs_later { 7 } else { 6 }, "{name} {theirs_later}: {after:?}");
        }
    }
    fs::remove_dir_all(&themes).unwrap();
}

/// A slow drive or a busy computer can delay everything after that.
#[gpui::test]
fn a_change_counts_from_the_key_press(cx: &mut TestAppContext) {
    use editor::keymap::{Change, Shortcut};
    use gpui::EntityInputHandler;
    alone();
    fs::write(config().join("settings.json"), "{ \"font_size\": 14 }").unwrap();
    fs::write(config().join("keybindings.json"), "[]").unwrap();
    let (w, cx) = start(cx, &[]);
    let tick = |cx: &mut VisualTestContext| { cx.executor().advance_clock(Duration::from_secs(1)); cx.run_until_parked(); };
    let folder = folder("key-press");
    assert!(std::process::Command::new("git").current_dir(&folder).args(["init", "--quiet", "--bare", "server"]).status().unwrap().success());
    w.update(cx, |w, cx| w.sync_with(folder.join("server").to_str().unwrap().into(), cx));
    wait("the first sync", &w, cx, |w| !w.is_syncing());
    let journal = || -> serde_json::Value { serde_json::from_str(&fs::read_to_string(editor::settings_screen::data_folder().join("sync/changes.json")).unwrap()).unwrap() };
    let now = || std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).unwrap().as_millis() as u64;

    w.update_in(cx, |w, window, cx| w.open(config().join("settings.json"), window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-a");
    cx.simulate_input("{ \"font_size\": 16 }");
    // Everything in the background waits until the test does.
    w.update_in(cx, |w, window, cx| w.run(&Run(Command::Save), window, cx));
    let pressed = now();
    std::thread::sleep(Duration::from_millis(50));
    tick(cx);
    assert_eq!(journal()["values"]["settings/font_size"], 16);
    assert!(journal()["times"]["settings/font_size"][0].as_u64().unwrap() <= pressed);

    // One that has to wait for another save, and then one with something typed after it.
    for (size, typed_after) in [(17, false), (18, true)] {
        cx.simulate_keystrokes("cmd-a");
        cx.simulate_input(&format!("{{ \"font_size\": {}, \"tab_size\": 4 }}", size + 10));
        w.update_in(cx, |w, window, cx| w.run(&Run(Command::Save), window, cx));
        let typed = w.update_in(cx, |w, window, cx| {
            w.run(&Run(Command::SelectAll), window, cx);
            w.replace_text_in_range(None, &format!("{{ \"font_size\": {size}, \"tab_size\": 4 }}"), window, cx);
            w.run(&Run(Command::Save), window, cx);
            now()
        });
        std::thread::sleep(Duration::from_millis(50));
        if typed_after { w.update_in(cx, |w, window, cx| w.replace_text_in_range(None, " ", window, cx)); }
        let later = now();
        tick(cx);
        tick(cx);
        assert_eq!(journal()["values"]["settings/font_size"], size);
        let time = journal()["times"]["settings/font_size"][0].as_u64().unwrap();
        assert!(if typed_after { time >= later } else { time <= typed }, "{size}: {time} {typed} {later}");
    }

    w.update(cx, |w, cx| w.change_shortcut(Change::Set { command: Command::Undo, old: None::<Shortcut>, keys: "cmd-7".into() }, cx));
    let pressed = now();
    std::thread::sleep(Duration::from_millis(50));
    tick(cx);
    assert_eq!(journal()["values"]["keys/mac//cmd-7"], "edit.undo");
    assert!(journal()["times"]["keys/mac//cmd-7"][0].as_u64().unwrap() <= pressed);
}

/// The answer to the first sync gets lost, so this computer doesn't know that it has worked.
#[gpui::test]
fn changes_count_after_a_first_sync_that_failed(cx: &mut TestAppContext) {
    use editor_sync::{Remote, Store, Sync, Unknown, Values};
    use serde_json::json;
    use std::os::unix::fs::PermissionsExt;
    struct Other(Values);
    impl Store for Other {
        fn read(&mut self) -> Result<(Values, Vec<Unknown>), editor_sync::Error> { Ok((self.0.clone(), vec![])) }
        fn apply(&mut self, changes: &Values, _: &Values, _: &dyn Fn(&str) -> bool) -> Result<(), editor_sync::Error> {
            self.0.extend(changes.clone());
            Ok(())
        }
    }
    alone();
    for in_file in [false, true] {
        remove_settings();
        let folder = folder("first-sync-failed").join(in_file.to_string());
        fs::create_dir_all(&folder).unwrap();
        let (w, cx) = start(cx, &[]);
        let tick = |cx: &mut VisualTestContext| { cx.executor().advance_clock(Duration::from_secs(1)); cx.run_until_parked(); };
        let set = |size: i32, w: &Entity<Workspace>, cx: &mut VisualTestContext| {
            if in_file { fs::write(config().join("settings.json"), format!("{{ \"font_size\": {size} }}")).unwrap(); } else { w.update(cx, |w, cx| w.set_shared_setting("font_size", json!(size), cx)).unwrap(); }
            tick(cx);
        };
        set(14, &w, cx);
        assert!(std::process::Command::new("git").current_dir(&folder).args(["init", "--quiet", "--bare", "server"]).status().unwrap().success());
        let hook = folder.join("server/hooks/post-receive");
        fs::write(&hook, "#!/bin/sh\nkill -9 $PPID\n").unwrap();
        fs::set_permissions(&hook, fs::Permissions::from_mode(0o755)).unwrap();
        let address = folder.join("server").to_str().unwrap().to_string();
        w.update(cx, |w, cx| w.sync_with(address.clone(), cx));
        wait("the first sync", &w, cx, |w| !w.is_syncing());
        assert!(w.read_with(cx, |w, _| w.sync_summary().starts_with("Sync problem")));
        fs::remove_file(&hook).unwrap();

        let remote = Remote::new(&address, None, std::env::var_os("PATH").unwrap()).unwrap();
        let (other, mut values) = (Sync::new(folder.join("other"), "other"), Other(Values::new()));
        other.run(&remote, &mut values, &|| true).unwrap();
        assert_eq!(values.0["settings/font_size"], 14);
        values.0.insert("settings/font_size".into(), json!(20));
        other.run(&remote, &mut values, &|| true).unwrap();
        // Later than that, this computer changes it and changes it back.
        for size in [16, 14] { set(size, &w, cx); }
        w.update(cx, |w, cx| w.sync_with(address.clone(), cx));
        wait("the second sync", &w, cx, |w| !w.is_syncing());
        assert!(w.read_with(cx, |w, _| w.sync_summary().starts_with("Synced")), "{}", w.read_with(cx, |w, _| w.sync_summary()));
        other.run(&remote, &mut values, &|| true).unwrap();
        assert_eq!(values.0["settings/font_size"], 14, "in the file: {in_file}");
        cx.update(|window, _| window.remove_window());
    }
}

#[gpui::test]
fn sessions_come_back_after_quitting_or_crashing(cx: &mut TestAppContext) {
    let folder = folder("session");
    let (file, gone, store) = (folder.join("a.py"), folder.join("gone.txt"), folder.join("store"));
    fs::write(&file, "one\ntwo\n").unwrap();
    fs::write(&gone, "x").unwrap();
    let restore = |w: &Entity<Workspace>, cx: &mut VisualTestContext, paths: Vec<PathBuf>| {
        w.update_in(cx, |w, window, cx| w.restore(&store, paths, window, cx));
        cx.run_until_parked();
    };
    let close = |w: Entity<Workspace>, cx: &mut VisualTestContext| {
        cx.update(|window, _| window.remove_window());
        drop(w);
        cx.run_until_parked();
    };
    {
        let (w, cx) = start(cx, &[]);
        restore(&w, cx, vec![file.clone()]);
        w.update_in(cx, |w, window, cx| w.open(gone.clone(), window, cx));
        cx.run_until_parked();
        cx.simulate_keystrokes("cmd-n");
        cx.simulate_input("never saved 漢");
        cx.simulate_keystrokes("ctrl-shift-tab ctrl-shift-tab down");
        cx.simulate_input("X");
        // A crash: nothing gets to run except what was already written.
        cx.executor().advance_clock(Duration::from_secs(1));
        cx.run_until_parked();
        close(w, cx);
    }
    fs::remove_file(&gone).unwrap();
    {
        let (w, cx) = start(cx, &[]);
        restore(&w, cx, vec![]);
        assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["a.py", "untitled"]);
        assert_eq!(text(&w, cx), "one\nXtwo\n");
        assert_eq!(w.read_with(cx, |w, _| (w.is_modified(), w.cursor().line, w.cursor().utf16)), (true, 1, 1));
        assert!(w.read_with(cx, |w, _| w.message().contains("gone.txt")));
        assert_eq!(fs::read_to_string(&file).unwrap(), "one\ntwo\n");
        // Quitting doesn't ask, because this comes back too.
        cx.simulate_input("Y");
        cx.simulate_keystrokes("cmd-q");
        assert!(!cx.has_pending_prompt());
        cx.run_until_parked();
    }
    // Opening the same file by hand while the session is still loading.
    {
        let (w, cx) = start(cx, &[&file]);
        restore(&w, cx, vec![]);
        assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["a.py", "untitled", "untitled"]);
        assert_eq!(text(&w, cx), "one\nXYtwo\n", "the unsaved text must not disappear");
        cx.simulate_keystrokes("cmd-w");
        cx.simulate_prompt_answer("Don't Save");
        cx.run_until_parked();
        // Put it back as it was, for the next part.
        while w.read_with(cx, |w, _| w.tab_names()[0] != "a.py" || w.text() != "one\ntwo\n") { cx.simulate_keystrokes("ctrl-tab"); }
        cx.simulate_keystrokes("cmd-up down right");
        cx.simulate_keystrokes("left");
        cx.simulate_input("XY");
        cx.simulate_keystrokes("cmd-q");
        cx.run_until_parked();
    }
    // Another program changes the file while the editor is closed.
    fs::write(&file, "theirs, and longer\n").unwrap();
    {
        let (w, cx) = start(cx, &[]);
        restore(&w, cx, vec![]);
        assert_eq!(text(&w, cx), "one\nXYtwo\n");
        cx.simulate_keystrokes("cmd-s");
        cx.run_until_parked();
        assert!(cx.has_pending_prompt(), "saving must not silently replace their changes");
        cx.simulate_prompt_answer("Replace");
        cx.run_until_parked();
        assert_eq!(fs::read_to_string(&file).unwrap(), "one\nXYtwo\n");
        assert!(!w.read_with(cx, |w, _| w.is_modified()));
        cx.simulate_keystrokes("ctrl-tab");
        assert_eq!(text(&w, cx), "never saved 漢");
        close(w, cx);
    }
}

#[gpui::test]
fn goto_anything_finds_files_lines_and_functions(cx: &mut TestAppContext) {
    let folder = folder("goto");
    for (name, text) in [("arrays/two_sum.py", "def two_sum(a):\n    pass\n\ndef test_a():\n    pass\n"), ("trees/invert.py", "1\n2\n3\n"), ("node_modules/two_sum.py", ""), (".hidden/two_sum.py", "")] {
        fs::create_dir_all(folder.join(name).parent().unwrap()).unwrap();
        fs::write(folder.join(name), text).unwrap();
    }
    fs::write(folder.join("start.txt"), "x\n").unwrap();
    let (w, cx) = start(cx, &[&folder.join("start.txt")]);
    let rows = |w: &Entity<Workspace>, cx: &mut VisualTestContext| w.read_with(cx, |w, _| w.goto_rows());
    cx.simulate_keystrokes("cmd-p");
    cx.run_until_parked();
    assert_eq!(rows(&w, cx), ["two_sum.py", "invert.py", "start.txt"], "the current file comes last");
    cx.simulate_input("inv:3");
    assert_eq!(rows(&w, cx), ["invert.py"]);
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    assert_eq!(w.read_with(cx, |w, _| (w.tab_names(), w.cursor().line)), (vec!["start.txt".into(), "invert.py".into()], 2));
    // Goes back if you change your mind.
    cx.simulate_keystrokes("cmd-g");
    cx.simulate_input("1");
    assert_eq!(w.read_with(cx, |w, _| w.cursor().line), 0);
    cx.simulate_keystrokes("escape");
    assert_eq!(w.read_with(cx, |w, _| w.cursor().line), 2);
    w.update_in(cx, |w, window, cx| w.open(folder.join("arrays/two_sum.py"), window, cx));
    cx.run_until_parked();
    wait("the functions", &w, cx, |w| w.style_at(0).is_some());
    cx.simulate_keystrokes("cmd-t");
    assert_eq!(rows(&w, cx), ["two_sum", "test_a"]);
    cx.simulate_input("ta");
    cx.simulate_keystrokes("enter");
    assert_eq!(w.read_with(cx, |w, _| (w.cursor().line, w.cursor().utf16)), (3, 4));
    assert!(text(&w, cx).starts_with("def two_sum"), "typing must go to the box");
    assert!(rows(&w, cx).is_empty());
    // From a file in one topic's folder, the whole repository is searched.
    fs::create_dir(folder.join(".git")).unwrap();
    cx.simulate_keystrokes("cmd-p");
    cx.simulate_input("trees");
    cx.run_until_parked();
    assert_eq!(rows(&w, cx), ["invert.py"]);
}

#[gpui::test]
fn the_shortcuts_you_expect(cx: &mut TestAppContext) {
    use editor::look::look;
    alone();
    let folder = folder("expected");
    let (one, two) = (folder.join("one/a.txt"), folder.join("two/b.txt"));
    for file in [&one, &two] {
        fs::create_dir_all(file.parent().unwrap()).unwrap();
        fs::write(file, "first\nsecond\n").unwrap();
    }
    let (w, cx) = start(cx, &[&one, &two]);
    cx.simulate_keystrokes("cmd-= cmd-+ cmd-=");
    assert_eq!(look().font_size, 17.);
    cx.simulate_keystrokes("cmd--");
    assert_eq!(look().font_size, 16.);
    assert!(!config().join("settings.json").exists(), "zooming must not change your other computers");
    cx.simulate_keystrokes("cmd-0");
    assert_eq!(look().font_size, 14.);
    for screen in ["cmd-,", "cmd-k cmd-s"] {
        cx.simulate_keystrokes(&format!("{screen} cmd-="));
        assert_eq!(look().font_size, 15., "{screen}");
        cx.simulate_keystrokes("cmd-0 escape");
    }
    for keys in ["ctrl-`", "cmd-j"] {
        cx.simulate_keystrokes(keys);
        assert!(w.read_with(cx, |w, _| w.is_panel_open()), "{keys}");
        cx.simulate_keystrokes(keys);
        assert!(!w.read_with(cx, |w, _| w.is_panel_open()), "{keys}");
    }
    cx.simulate_keystrokes("alt-down");
    assert_eq!(text(&w, cx), "second\nfirst\n");
    cx.simulate_keystrokes("alt-up cmd-right alt-backspace cmd-z");
    assert_eq!(text(&w, cx), "first\nsecond\n");
    cx.simulate_keystrokes("cmd-g");
    cx.simulate_input("2");
    cx.simulate_keystrokes("enter");
    assert_eq!(w.read_with(cx, |w, _| w.cursor().line), 1);
    // Recent folders, the latest first, and then the files in the one you choose.
    let rows = |w: &Entity<Workspace>, cx: &mut VisualTestContext| w.read_with(cx, |w, _| w.goto_rows());
    cx.simulate_keystrokes("cmd-r");
    assert_eq!(rows(&w, cx), ["two", "one", "Open another folder…"]);
    cx.simulate_keystrokes("down enter");
    cx.run_until_parked();
    cx.simulate_input("a.t");
    assert_eq!(rows(&w, cx), ["a.txt"]);
    cx.simulate_keystrokes("escape cmd-r escape cmd-shift-p");
    cx.simulate_input("select all");
    assert_eq!(rows(&w, cx)[0], "Select: All");
    cx.simulate_keystrokes("enter");
    assert_eq!(w.read_with(cx, |w, _| w.selected()), ["first\nsecond\n"]);
    let _ = fs::remove_file(config().join("this-machine.json"));
}

#[gpui::test]
fn solving_a_problem_ticks_it_off(cx: &mut TestAppContext) {
    let _turn = PROGRESS.lock().unwrap_or_else(|poisoned| poisoned.into_inner());
    let (w, cx) = start(cx, &[]);
    let _ = fs::remove_file(config().join("progress.json"));
    for file in ["problem-list.json", "problem-language.json"] { let _ = fs::remove_file(editor::settings_screen::data_folder().join(file)); }
    let rows = |w: &Entity<Workspace>, cx: &mut VisualTestContext| w.read_with(cx, |w, _| w.problem_rows());
    cx.simulate_keystrokes("cmd-l");
    assert_eq!((rows(&w, cx).len(), rows(&w, cx)[0].clone()), (75, ("Two Sum".into(), "new")));
    cx.simulate_input("easy anagram");
    assert_eq!(rows(&w, cx), [("Valid Anagram".into(), "new")]);
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["valid_anagram.py"]);
    let line = w.read_with(cx, |w, _| w.cursor().line);
    assert_eq!(text(&w, cx).lines().nth(line), Some("    pass"), "ready to start writing");
    let run = |w: &Entity<Workspace>, cx: &mut VisualTestContext| {
        cx.simulate_keystrokes("cmd-b");
        wait("the tests", w, cx, |w| !w.tests_running());
    };
    run(&w, cx);
    let failed = |w: &Entity<Workspace>, cx: &mut VisualTestContext| w.read_with(cx, |w, _| (w.test_results().len(), w.test_summary()));
    let (count, summary) = failed(&w, cx);
    assert!(count >= 25 && summary == format!("{count} failed"), "{summary}");
    // The tests are in a file of their own, and the answer's file has none.
    let practice = editor::problems::practice_folder();
    assert!(practice.join("tests/test_valid_anagram.py").exists() && !text(&w, cx).contains("test_example"));
    let shown = w.read_with(cx, |w, _| w.test_results()[0].clone());
    assert_eq!(shown.code, "assert is_anagram(\"anagram\", \"nagaram\") == True");
    // Not solved by an answer that only gets some of it right.
    let edit = |answer: &str, cx: &mut VisualTestContext| {
        cx.simulate_keystrokes("cmd-f");
        cx.simulate_input("    pass");
        settle(&w, cx);
        cx.simulate_keystrokes("escape");
        cx.simulate_input(answer);
    };
    edit("    return True", cx);
    run(&w, cx);
    cx.simulate_keystrokes("cmd-l");
    assert_eq!(rows(&w, cx)[0], ("Valid Anagram".into(), "started"));
    cx.simulate_keystrokes("ctrl-tab cmd-z");
    edit("    return sorted(first) == sorted(second)", cx);
    run(&w, cx);
    assert_eq!(w.read_with(cx, |w, _| w.message().to_string()), "Valid Anagram solved in Python! That's 1 of 75 in Grind 75.");
    cx.simulate_keystrokes("cmd-l");
    assert_eq!(rows(&w, cx)[0].1, "solved");
    // It's in the other list too, which is remembered when you come back.
    cx.simulate_keystrokes("tab");
    assert_eq!(rows(&w, cx), [("Valid Anagram".into(), "solved")]);
    cx.simulate_keystrokes("escape");
    assert_eq!((rows(&w, cx).len(), rows(&w, cx)[0].clone()), (150, ("Merge Sorted Array".into(), "new")));
    cx.simulate_keystrokes("escape cmd-l");
    assert_eq!(rows(&w, cx).len(), 150);
    cx.simulate_keystrokes("tab");
    assert_eq!(rows(&w, cx).len(), 75);
    // Another search takes the place of the last one.
    cx.simulate_input("two sum");
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-l");
    cx.simulate_input("easy anagram");
    assert_eq!(rows(&w, cx), [("Valid Anagram".into(), "solved")]);
    cx.simulate_keystrokes("ctrl-tab cmd-w cmd-l");
    // C++ has its own progress and its own files. The language is remembered too.
    cx.simulate_input("easy anagram");
    cx.simulate_keystrokes("shift-tab");
    assert_eq!(rows(&w, cx), [("Valid Anagram".into(), "new")]);
    cx.simulate_keystrokes("escape escape cmd-l");
    cx.simulate_input("easy anagram");
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    assert_eq!(w.read_with(cx, |w, _| w.tab_names()), ["valid_anagram.py", "valid_anagram.cpp"]);
    cx.simulate_input("sort(first.begin(), first.end()); sort(second.begin(), second.end()); return first == second;");
    run(&w, cx);
    assert_eq!(w.read_with(cx, |w, _| w.message().to_string()), "Valid Anagram solved in C++! That's 1 of 75 in Grind 75.");
    cx.simulate_keystrokes("cmd-w cmd-l escape shift-tab");
    cx.run_until_parked();
    assert_eq!(rows(&w, cx).len(), 75);
    cx.simulate_input("easy anagram");
    // Opening it again keeps the answer.
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    assert!(text(&w, cx).contains("return sorted(first)"));

    // Starting over keeps the answer in a file of its own, with what wasn't saved yet.
    let (file, kept) = (practice.join("valid_anagram.py"), |i| practice.join(format!("old answers/valid_anagram_{i}.py")));
    cx.simulate_keystrokes("cmd-up");
    cx.simulate_input("# mine\n");
    let answer = text(&w, cx);
    let start_over = |w: &Entity<Workspace>, cx: &mut VisualTestContext| {
        w.update_in(cx, |w, window, cx| w.start_over("Valid Anagram", window, cx));
        cx.run_until_parked();
    };
    start_over(&w, cx);
    assert!(w.read_with(cx, |w, _| w.message().contains("old answers")), "{}", w.read_with(cx, |w, _| w.message().to_string()));
    let fresh = text(&w, cx);
    let line = w.read_with(cx, |w, _| w.cursor().line);
    assert_eq!(fresh.lines().nth(line), Some("    pass"));
    assert!(!w.read_with(cx, |w, _| w.is_modified()));
    assert_eq!((fs::read_to_string(&file).unwrap(), fs::read_to_string(kept(1)).unwrap()), (fresh.clone(), answer.clone()));
    cx.simulate_keystrokes("cmd-l");
    assert_eq!(rows(&w, cx)[0], ("Valid Anagram".into(), "solved"), "it stays ticked off");
    // Undo brings it back, and it works without a tab as well.
    cx.simulate_keystrokes("ctrl-tab cmd-z cmd-s");
    cx.run_until_parked();
    assert_eq!(fs::read_to_string(&file).unwrap(), answer);
    cx.simulate_keystrokes("cmd-w");
    cx.run_until_parked();
    start_over(&w, cx);
    assert_eq!((text(&w, cx), fs::read_to_string(&file).unwrap(), fs::read_to_string(kept(2)).unwrap()), (fresh.clone(), fresh.clone(), answer));
    // A version that another program saved is never replaced.
    fs::write(&file, "theirs").unwrap();
    start_over(&w, cx);
    assert_eq!((fs::read_to_string(&file).unwrap(), kept(3).exists()), ("theirs".into(), false));
}

/// Such as a pipe, which could wait forever.
#[gpui::test]
fn problems_that_arent_files_are_left_alone(cx: &mut TestAppContext) {
    use std::os::unix::fs::OpenOptionsExt;
    let _turn = PROGRESS.lock().unwrap_or_else(|poisoned| poisoned.into_inner());
    let (w, cx) = start(cx, &[]);
    let _ = fs::remove_file(editor::settings_screen::data_folder().join("problem-language.json"));
    let practice = editor::problems::practice_folder();
    fs::create_dir_all(&practice).unwrap();
    let pipe = practice.join("climbing_stairs.py");
    assert!(std::process::Command::new("/usr/bin/mkfifo").arg(&pipe).status().unwrap().success());
    // Opening it to write only works while something waits to read it, which this then ends.
    let (done, read, started) = (std::sync::atomic::AtomicBool::new(false), std::sync::atomic::AtomicBool::new(false), Instant::now());
    std::thread::scope(|scope| {
        use std::sync::atomic::Ordering::Relaxed;
        scope.spawn(|| while !done.load(Relaxed) && started.elapsed().as_secs() < 60 {
            const O_NONBLOCK: i32 = 4;
            if fs::OpenOptions::new().write(true).custom_flags(O_NONBLOCK).open(&pipe).is_ok() { read.store(true, Relaxed); }
            std::thread::sleep(Duration::from_millis(5));
        });
        cx.simulate_keystrokes("cmd-l");
        cx.simulate_input("climbing");
        let rows = w.read_with(cx, |w, _| w.problem_rows());
        cx.simulate_keystrokes("enter");
        cx.run_until_parked();
        w.update_in(cx, |w, window, cx| w.start_over("Climbing Stairs", window, cx));
        done.store(true, Relaxed);
        assert_eq!(rows, [("Climbing Stairs".into(), "new")]);
    });
    fs::remove_file(&pipe).unwrap();
    assert!(!read.load(std::sync::atomic::Ordering::Relaxed), "it was read");
    assert_eq!(w.read_with(cx, |w, _| (w.tab_names(), w.message().to_string())), (vec!["untitled".to_string()], "Couldn't start over, so your answer wasn't changed: it isn't a file".to_string()));
}

/// In earlier versions, the tests were in the same file as the answer.
#[gpui::test]
fn older_problem_files_get_the_latest_tests(cx: &mut TestAppContext) {
    use std::os::unix::fs::PermissionsExt;
    let _turn = PROGRESS.lock().unwrap_or_else(|poisoned| poisoned.into_inner());
    let (w, cx) = start(cx, &[]);
    let practice = editor::problems::practice_folder();
    let _ = fs::remove_file(editor::settings_screen::data_folder().join("problem-language.json"));
    fs::create_dir_all(&practice).unwrap();
    let (file, tests) = (practice.join("invert_binary_tree.py"), practice.join("tests/test_invert_binary_tree.py"));
    let old = include_str!("invert_binary_tree_1.py");
    let answer = "    if root:\n        root.left, root.right = invert(root.right), invert(root.left)\n    return root";
    let own = "\n\ndef test_mine():\n    assert invert(None) is None\n";
    let mine = old.replacen("    pass", answer, 1);
    fs::write(&file, &mine).unwrap();
    // While it's open, it's updated when the tests run.
    w.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
    cx.run_until_parked();
    assert_eq!(text(&w, cx), mine);
    // Your cursor stays where you were writing, also at the very end of the answer.
    let place = |w: &Entity<Workspace>, cx: &mut VisualTestContext| {
        let cursor = w.read_with(cx, |w, _| w.cursor());
        (text(w, cx).lines().nth(cursor.line).unwrap_or("").to_string(), cursor.utf16)
    };
    for _ in 0..mine.lines().position(|line| line == "    return root").unwrap() {
        cx.simulate_keystrokes("down");
    }
    cx.simulate_keystrokes("cmd-right");
    let end = ("    return root".to_string(), 15);
    assert_eq!(place(&w, cx), end);
    let run = |w: &Entity<Workspace>, cx: &mut VisualTestContext| {
        cx.simulate_keystrokes("cmd-b");
        wait("the tests", w, cx, |w| !w.tests_running());
    };
    run(&w, cx);
    assert_eq!(place(&w, cx), end);
    let (now, now_tests) = (fs::read_to_string(&file).unwrap(), fs::read_to_string(&tests).unwrap());
    assert!(now.ends_with(&format!("{answer}\n")) && !now.contains("def test_") && now.contains("class TreeNode"), "{now}");
    assert!(now_tests.contains("def test_random_1()"), "{now_tests}");
    assert!(w.read_with(cx, |w, _| w.message().contains("solved")), "{}", w.read_with(cx, |w, _| w.message().to_string()));
    // Running from the tests themselves is the same. Yours at the end run too, and stay.
    fs::write(&tests, format!("{now_tests}{own}")).unwrap();
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    run(&w, cx);
    let ran = |w: &Entity<Workspace>, name: &str, cx: &mut VisualTestContext| w.read_with(cx, |w, _| w.test_results().iter().filter(|result| result.name == name).count());
    assert!(w.read_with(cx, |w, _| w.test_summary().ends_with(" passed")));
    assert_eq!((ran(&w, "test_mine", cx), fs::read_to_string(&file).unwrap(), fs::read_to_string(&tests).unwrap()), (1, now.clone(), format!("{now_tests}{own}")));
    // Deleting them brings the original ones back, also while they're open.
    fs::remove_file(&tests).unwrap();
    // You did that in another program, and come back.
    cx.deactivate_window();
    cx.update(|window, _| window.activate_window());
    cx.run_until_parked();
    run(&w, cx);
    assert_eq!((ran(&w, "test_mine", cx), fs::read_to_string(&tests).unwrap(), text(&w, cx)), (0, now_tests.clone(), now_tests.clone()));
    assert!(!w.read_with(cx, |w, _| w.is_modified()));
    // Another file that was deleted doesn't keep it from running.
    let other = tests.with_file_name("scratch.txt");
    fs::write(&other, "other").unwrap();
    w.update_in(cx, |w, window, cx| w.open(other.clone(), window, cx));
    cx.run_until_parked();
    fs::remove_file(&other).unwrap();
    cx.deactivate_window();
    cx.update(|window, _| window.activate_window());
    cx.run_until_parked();
    assert!(w.read_with(cx, |w, _| w.is_modified()));
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    run(&w, cx);
    assert!(w.read_with(cx, |w, _| w.test_summary().ends_with(" passed")) && !other.exists());
    // Also with Run again.
    fs::remove_file(&tests).unwrap();
    w.update_in(cx, |w, window, cx| w.run_tests_again(window, cx));
    assert!(w.read_with(cx, |w, _| w.tests_running() && w.test_results().is_empty()));
    wait("the tests", &w, cx, |w| !w.tests_running());
    assert_eq!((w.read_with(cx, |w, _| w.test_summary() == format!("{} passed", w.test_results().len())), fs::read_to_string(&tests).unwrap()), (true, now_tests.clone()));
    w.update_in(cx, |w, window, cx| w.open(other.clone(), window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-w");
    cx.simulate_prompt_answer("Don't Save");
    cx.run_until_parked();
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    // But that doesn't save what you're still writing, even if it's nothing.
    cx.simulate_keystrokes("cmd-a backspace");
    w.update_in(cx, |w, window, cx| w.run_tests_again(window, cx));
    cx.run_until_parked();
    assert_eq!((fs::read_to_string(&tests).unwrap(), text(&w, cx), w.read_with(cx, |w, _| (w.is_modified(), w.tests_running()))), (now_tests.clone(), String::new(), (true, false)));
    assert!(w.read_with(cx, |w, _| w.message().starts_with("Save your changes first")));
    // Nor does opening the problem, also if the answer is gone.
    for gone in [false, true] {
        if gone {
            cx.simulate_keystrokes("cmd-w");
            cx.run_until_parked();
            fs::remove_file(&file).unwrap();
        }
        cx.simulate_keystrokes("cmd-l");
        cx.simulate_input("invert");
        cx.simulate_keystrokes("enter");
        cx.run_until_parked();
        assert_eq!(fs::read_to_string(&tests).unwrap(), now_tests);
        assert_eq!(text(&w, cx).contains(answer), !gone);
        cx.simulate_keystrokes("cmd-l cmd-w");
        cx.run_until_parked();
    }
    fs::write(&file, &now).unwrap();
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    assert_eq!(text(&w, cx), "");
    cx.simulate_keystrokes("cmd-z");
    cx.run_until_parked();
    assert_eq!(text(&w, cx), now_tests);
    // If they're deleted while you were still writing, saving asks first, as always. Also if the folder is gone.
    cx.simulate_keystrokes("cmd-down");
    cx.simulate_input("def test_mine(): pass\n");
    fs::remove_dir_all(tests.parent().unwrap()).unwrap();
    cx.simulate_keystrokes("cmd-b");
    cx.run_until_parked();
    cx.simulate_prompt_answer("Replace");
    wait("the tests", &w, cx, |w| !w.tests_running());
    assert_eq!((ran(&w, "test_mine", cx), fs::read_to_string(&tests).unwrap()), (1, format!("{now_tests}def test_mine(): pass\n")));
    // If Run again is refused meanwhile, nothing runs after saving either.
    cx.simulate_input("# More\n");
    fs::remove_file(&tests).unwrap();
    cx.simulate_keystrokes("cmd-b");
    cx.run_until_parked();
    assert!(w.read_with(cx, |w, _| w.tests_running()));
    w.update_in(cx, |w, window, cx| w.run_tests_again(window, cx));
    cx.simulate_prompt_answer("Replace");
    cx.run_until_parked();
    assert_eq!((w.read_with(cx, |w, _| (w.is_modified(), w.tests_running())), tests.exists()), ((false, false), true));
    fs::write(&tests, &now_tests).unwrap();
    cx.simulate_keystrokes("cmd-w cmd-w");
    cx.run_until_parked();
    // Run again takes old tests out of an open answer, and that doesn't count as a change of yours.
    fs::write(&file, &mine).unwrap();
    fs::remove_file(&tests).unwrap();
    w.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
    cx.run_until_parked();
    w.update_in(cx, |w, window, cx| w.run_tests_again(window, cx));
    assert!(w.read_with(cx, |w, _| w.tests_running()));
    wait("the tests", &w, cx, |w| !w.tests_running());
    assert!(w.read_with(cx, |w, _| w.test_summary() == format!("{} passed", w.test_results().len()) && !w.is_modified()), "{}", w.read_with(cx, |w, _| w.message().to_string()));
    assert_eq!((text(&w, cx), fs::read_to_string(&file).unwrap(), fs::read_to_string(&tests).unwrap()), (now.clone(), now.clone(), now_tests.clone()));
    cx.simulate_keystrokes("cmd-z");
    cx.run_until_parked();
    assert_eq!(text(&w, cx), mine);
    cx.simulate_keystrokes("shift-cmd-z cmd-w");
    cx.run_until_parked();
    // Your own test below older ones isn't part of the change, so what's selected there stays. The
    // latest tests begin like it.
    let older = include_str!("test_invert_binary_tree_1.py").trim_end();
    fs::write(&tests, format!("{older}\n\n\ndef test_mine():\n    pass\n")).unwrap();
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-down up up shift-down");
    run(&w, cx);
    cx.simulate_input("X");
    assert_eq!(text(&w, cx), format!("{}\n\n\nX    pass\n", now_tests.trim_end()));
    cx.simulate_keystrokes("cmd-w");
    cx.run_until_parked();
    cx.simulate_prompt_answer("Don't Save");
    cx.run_until_parked();
    // With a change of yours in them, they stay, and it says why nothing is ticked off.
    fs::write(&tests, older.replacen("assert ", "assert  ", 1)).unwrap();
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    run(&w, cx);
    assert!(w.read_with(cx, |w, _| w.message().starts_with("All passed, but the tests were changed")), "{}", w.read_with(cx, |w, _| w.message().to_string()));
    cx.simulate_keystrokes("cmd-w");
    cx.run_until_parked();
    fs::write(&tests, &now_tests).unwrap();
    // An answer whose file is gone is still in its tab, and nothing is written over that.
    w.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
    cx.run_until_parked();
    fs::remove_file(&file).unwrap();
    cx.simulate_keystrokes("cmd-l");
    cx.simulate_input("invert");
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    assert_eq!((text(&w, cx), file.exists()), (now.clone(), false));
    assert!(w.read_with(cx, |w, _| w.message().contains("still open here")));
    // Also if you close it and open the problem before that's known.
    cx.simulate_keystrokes("cmd-s");
    cx.run_until_parked();
    fs::remove_file(&file).unwrap();
    w.update_in(cx, |w, window, cx| {
        w.run(&Run(Command::CloseTab), window, cx);
        w.run(&Run(Command::Problems), window, cx);
        // What you searched for is still there.
        w.run(&Run(Command::Newline), window, cx);
    });
    cx.run_until_parked();
    assert_eq!((text(&w, cx), file.exists()), (now.clone(), false));
    // It's the only copy, so closing it asks.
    cx.simulate_keystrokes("cmd-w");
    cx.run_until_parked();
    cx.simulate_prompt_answer("Cancel");
    cx.run_until_parked();
    assert_eq!(text(&w, cx), now);
    cx.simulate_keystrokes("cmd-s");
    cx.run_until_parked();
    assert!(!cx.has_pending_prompt() && !w.read_with(cx, |w, _| w.is_modified()));
    assert_eq!(fs::read_to_string(&file).unwrap(), now);
    cx.simulate_keystrokes("cmd-l cmd-w cmd-w");
    cx.run_until_parked();
    // If another program has put older tests back, those are what's updated and run.
    let older = include_str!("test_invert_binary_tree_1.py");
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    // Nothing is taken out of the tab and put back, so your cursor stays in what's new in them.
    let new = now_tests.lines().position(|line| line == "def test_every_call_starts_fresh():").unwrap();
    for _ in 0..new { cx.simulate_keystrokes("down"); }
    let cursor = w.read_with(cx, |w, _| w.cursor());
    fs::write(&tests, older).unwrap();
    w.update_in(cx, |w, window, cx| w.run_tests_again(window, cx));
    wait("the tests", &w, cx, |w| !w.tests_running());
    assert_eq!((text(&w, cx).trim_end(), fs::read_to_string(&tests).unwrap().trim_end(), ran(&w, "test_every_call_starts_fresh", cx)), (now_tests.trim_end(), now_tests.trim_end(), 1));
    assert_eq!((cursor.line, w.read_with(cx, |w, _| w.cursor())), (new, cursor));
    // Something that isn't a file is never waited for.
    fs::remove_file(&tests).unwrap();
    assert!(std::process::Command::new("mkfifo").arg(&tests).status().unwrap().success());
    w.update_in(cx, |w, window, cx| w.run_tests_again(window, cx));
    cx.run_until_parked();
    assert!(w.read_with(cx, |w, _| !w.tests_running() && w.message().contains("isn't a file")), "{}", w.read_with(cx, |w, _| w.message().to_string()));
    fs::remove_file(&tests).unwrap();
    fs::write(&tests, &now_tests).unwrap();
    cx.simulate_keystrokes("cmd-w");
    cx.run_until_parked();
    // An answer that can't be written still opens, with the changes in its tab.
    fs::write(&file, &mine).unwrap();
    fs::set_permissions(&file, fs::Permissions::from_mode(0o444)).unwrap();
    w.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-l");
    cx.simulate_input("invert");
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    let writable = fs::OpenOptions::new().write(true).open(&file).is_ok();
    assert!(writable || (text(&w, cx) == now && fs::read_to_string(&file).unwrap() == mine), "{}", text(&w, cx));
    fs::set_permissions(&file, fs::Permissions::from_mode(0o644)).unwrap();
    cx.simulate_keystrokes("cmd-l cmd-w cmd-w");
    cx.run_until_parked();
    if cx.has_pending_prompt() {
        cx.simulate_prompt_answer("Don't Save");
        cx.run_until_parked();
    }
    // Also if it wasn't open yet.
    if !writable {
        fs::set_permissions(&file, fs::Permissions::from_mode(0o444)).unwrap();
        cx.simulate_keystrokes("cmd-l");
        cx.simulate_input("invert");
        cx.simulate_keystrokes("enter");
        cx.run_until_parked();
        assert_eq!(text(&w, cx), mine);
        assert!(w.read_with(cx, |w, _| w.message().starts_with("Couldn't prepare")));
        fs::set_permissions(&file, fs::Permissions::from_mode(0o644)).unwrap();
        cx.simulate_keystrokes("cmd-l cmd-w cmd-w");
        cx.run_until_parked();
    }
    // While you're writing in older tests, the old ones in the answer stay too.
    fs::write(&tests, older).unwrap();
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-down");
    cx.simulate_input("# Mine\n");
    cx.simulate_keystrokes("cmd-l");
    cx.simulate_input("invert");
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    let half = fs::read_to_string(&file).unwrap();
    assert!(half.contains("# ---- Tests ----") && half.contains(now.lines().find(|line| line.contains("Press Cmd+B")).unwrap()), "{half}");
    assert_eq!((text(&w, cx), fs::read_to_string(&tests).unwrap()), (half, older.to_string()));
    cx.simulate_keystrokes("cmd-l cmd-w cmd-w cmd-w");
    cx.run_until_parked();
    cx.simulate_prompt_answer("Don't Save");
    cx.run_until_parked();
    fs::write(&file, &mine).unwrap();
    fs::write(&tests, &now_tests).unwrap();
    // While you're writing in the tests, only the answer is updated.
    w.update_in(cx, |w, window, cx| w.open(tests.clone(), window, cx));
    cx.run_until_parked();
    cx.simulate_keystrokes("cmd-down");
    cx.simulate_input("# Mine\n");
    cx.simulate_keystrokes("cmd-l");
    cx.simulate_input("invert");
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    assert_eq!((text(&w, cx), fs::read_to_string(&file).unwrap(), fs::read_to_string(&tests).unwrap()), (now.clone(), now.clone(), now_tests.clone()));
    cx.simulate_keystrokes("cmd-l cmd-w cmd-w cmd-w");
    cx.run_until_parked();
    cx.simulate_prompt_answer("Don't Save");
    cx.run_until_parked();
    // While it's closed, when it's opened from the list.
    fs::write(&file, &mine).unwrap();
    cx.simulate_keystrokes("cmd-l");
    cx.simulate_input("invert");
    cx.simulate_keystrokes("enter");
    cx.run_until_parked();
    assert_eq!((text(&w, cx), fs::read_to_string(&file).unwrap()), (now.clone(), now));
    assert_eq!(fs::read_to_string(&tests).unwrap(), now_tests);
    cx.simulate_keystrokes("cmd-w");
    cx.run_until_parked();
    // With tests of your own in it, they all stay there, and run beside the new ones.
    fs::write(&file, format!("{mine}{own}")).unwrap();
    w.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
    cx.run_until_parked();
    run(&w, cx);
    let kept = fs::read_to_string(&file).unwrap();
    assert!(kept.ends_with(own) && kept.contains("# ---- Tests ----") && kept.contains(answer), "{kept}");
    assert_eq!((ran(&w, "test_mine", cx), ran(&w, "test_example", cx), ran(&w, "test_random_1", cx)), (1, 2, 1));
    let _ = fs::remove_file(config().join("progress.json"));
}

#[gpui::test]
fn python_and_cpp_indent_themselves(cx: &mut TestAppContext) {
    let folder = folder("auto-indent");
    let (py, cpp) = (folder.join("a.py"), folder.join("a.cpp"));
    fs::write(&py, "").unwrap();
    fs::write(&cpp, "").unwrap();
    let (w, cx) = start(cx, &[&py]);
    let typed = |lines: &[&str], cx: &mut VisualTestContext| for line in lines {
        cx.simulate_input(line);
        cx.simulate_keystrokes("escape enter");
    };
    typed(&["for x in y:", "if x:", "continue", "else:", "break"], cx);
    cx.simulate_keystrokes("backspace");
    cx.simulate_input("z");
    assert_eq!(text(&w, cx), "for x in y:\n    if x:\n        continue\n    else:\n        break\nz");
    w.update_in(cx, |w, window, cx| w.open(cpp, window, cx));
    cx.run_until_parked();
    typed(&["int f() {", "return 1;"], cx);
    cx.simulate_input("}");
    assert_eq!(text(&w, cx), "int f() {\n    return 1;\n}");
}

#[gpui::test]
fn backtick_shows_and_hides_the_panel(cx: &mut TestAppContext) {
    let folder = folder("backtick");
    let (code, notes) = (folder.join("a.py"), folder.join("notes.txt"));
    fs::write(&code, "x = \"ab\"\n# note\n").unwrap();
    fs::write(&notes, "").unwrap();
    let (w, cx) = start(cx, &[&code]);
    wait("colours", &w, cx, |w| w.style_at(0).is_some() || w.style_at(4).is_some());
    let open = |w: &Entity<Workspace>, cx: &mut VisualTestContext| w.read_with(cx, |w, _| w.is_panel_open());
    cx.simulate_input("`");
    assert!(open(&w, cx));
    // Also right after a string, and on an empty line.
    cx.simulate_keystrokes("cmd-right");
    cx.simulate_input("`");
    assert!(!open(&w, cx));
    cx.simulate_keystrokes("cmd-down");
    cx.simulate_input("`");
    assert!(open(&w, cx));
    assert_eq!(text(&w, cx), "x = \"ab\"\n# note\n", "nothing was typed");
    // Inside a string and at the end of a comment, it's an ordinary character.
    cx.simulate_keystrokes("cmd-up cmd-right left left");
    cx.simulate_input("`");
    wait("the string", &w, cx, |w| w.text().contains("a`b"));
    cx.simulate_keystrokes("down cmd-right");
    cx.simulate_input("`");
    assert!(text(&w, cx).contains("# note`"), "{}", text(&w, cx));
    // In the find box and in other files too.
    cx.simulate_keystrokes("cmd-f");
    cx.simulate_input("`");
    settle(&w, cx);
    assert_eq!(w.read_with(cx, |w, _| w.match_count()), 2);
    cx.simulate_keystrokes("escape");
    w.update_in(cx, |w, window, cx| w.open(notes, window, cx));
    cx.run_until_parked();
    cx.simulate_input("`");
    assert_eq!(text(&w, cx), "`");
}

/// With the real language servers, which offer hundreds of names after a colon if they're asked.
#[gpui::test]
fn enter_after_a_colon_starts_a_new_line(cx: &mut TestAppContext) {
    let folder = folder("colon");
    let (py, cpp) = (folder.join("a.py"), folder.join("a.cpp"));
    fs::write(&py, "value = 1\n").unwrap();
    fs::write(&cpp, "int value = 1;\n").unwrap();
    let (w, cx) = start(cx, &[&py, &cpp]);
    for (file, typed, wanted) in [(&py, "if value:", "if value:\n    "), (&cpp, "struct S { public:", "struct S { public:\n")] {
        w.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
        cx.run_until_parked();
        // Once it answers for a name, it's ready.
        cx.simulate_keystrokes("cmd-down");
        cx.simulate_input("val");
        let listed = |w: &Workspace| w.completions().iter().any(|item| item.contains("value"));
        // A server that has only just started can answer with nothing. The next letter asks again.
        for _ in 0..20 {
            let asked = Instant::now();
            while !w.read_with(cx, |w, _| listed(w)) && asked.elapsed().as_secs() < 1 {
                std::thread::sleep(Duration::from_millis(10));
                cx.run_until_parked();
            }
            if w.read_with(cx, |w, _| listed(w)) { break; }
            cx.simulate_keystrokes("backspace");
            cx.simulate_input("l");
        }
        wait("completions", &w, cx, listed);
        cx.simulate_keystrokes("backspace backspace backspace");
        assert!(w.read_with(cx, |w, _| w.completions().is_empty()), "nothing is typed any more");
        cx.simulate_input(typed);
        for _ in 0..20 {
            std::thread::sleep(Duration::from_millis(25));
            cx.run_until_parked();
        }
        cx.simulate_keystrokes("enter");
        assert!(text(&w, cx).trim_end_matches(' ').ends_with(wanted.trim_end_matches(' ')), "{}", text(&w, cx));
        cx.simulate_keystrokes("cmd-z cmd-z cmd-z cmd-s");
        cx.run_until_parked();
    }
}

#[gpui::test]
fn backticks_are_typed_in_text(cx: &mut TestAppContext) {
    let folder = folder("backticks-in-text");
    let (py, cpp) = (folder.join("a.py"), folder.join("a.cpp"));
    fs::write(&py, "").unwrap();
    fs::write(&cpp, "").unwrap();
    let (w, cx) = start(cx, &[&py]);
    let texts = [(&py, "print(\"use `ls`\")"), (&py, "# é`"), (&cpp, "auto s = \"a`b\";"), (&cpp, "// é`"), (&cpp, "/* é`"), (&py, "s = \"a\\\nb`")];
    for ((file, typed), wait) in texts.into_iter().flat_map(|text| [(text, true), (text, false)]) {
        w.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
        cx.run_until_parked();
        cx.simulate_keystrokes("cmd-a backspace");
        for c in typed.chars() {
            // The colours follow a moment after typing, but not everyone waits for them.
            if c == '`' && wait {
                for _ in 0..8 { std::thread::sleep(Duration::from_millis(10)); cx.run_until_parked(); }
            }
            cx.simulate_input(&c.to_string());
        }
        assert_eq!((text(&w, cx), w.read_with(cx, |w, _| w.is_panel_open())), (typed.to_string(), false));
        cx.simulate_keystrokes("cmd-s");
        cx.run_until_parked();
    }
}

#[gpui::test]
fn backticks_show_the_tests_in_code(cx: &mut TestAppContext) {
    let folder = folder("backticks-in-code");
    // At each |, also inside a value in a string. The colours call some of that a string.
    for (i, marked) in ["s = f\"{ | x}\"", "s = f\"{x|y}\"", "s = f\"\"\"a\n{| x}\"\"\"", "s = \"a\"|", "# a\n| x = 1"].into_iter().enumerate() {
        let file = folder.join(format!("{i}.py"));
        let (before, after) = marked.split_once('|').unwrap();
        fs::write(&file, format!("{before}{after}")).unwrap();
        let (w, cx) = start(cx, &[&file]);
        for _ in 0..8 { std::thread::sleep(Duration::from_millis(10)); cx.run_until_parked(); }
        cx.simulate_keystrokes("cmd-up");
        for _ in before.chars() { cx.simulate_keystrokes("right"); }
        cx.simulate_input("`");
        assert_eq!((text(&w, cx), w.read_with(cx, |w, _| w.is_panel_open())), (format!("{before}{after}"), true), "{marked}");
    }
}

#[gpui::test]
fn a_copied_line_is_pasted_as_a_line(cx: &mut TestAppContext) {
    let path = folder("lines").join("a.py");
    fs::write(&path, "    x = 1\ny = 2\n").unwrap();
    let (w, cx) = start(cx, &[&path]);
    // Duplicates the line, from the end of it.
    cx.simulate_keystrokes("cmd-right cmd-c cmd-v");
    assert_eq!(text(&w, cx), "    x = 1\n    x = 1\ny = 2\n");
    cx.simulate_input("0");
    assert_eq!(text(&w, cx), "    x = 1\n    x = 10\ny = 2\n");
    // Moves one.
    cx.simulate_keystrokes("cmd-x down cmd-left right cmd-v");
    assert_eq!(text(&w, cx), "    x = 1\ny = 2\n    x = 10\n");
    // What was selected goes where the cursor is.
    cx.simulate_keystrokes("cmd-up cmd-right shift-left cmd-c cmd-v cmd-v");
    assert_eq!(text(&w, cx), "    x = 11\ny = 2\n    x = 10\n");
}

#[gpui::test]
fn cutting_leaves_other_cursors_alone(cx: &mut TestAppContext) {
    let file = folder("cutting").join("a.txt");
    fs::write(&file, "foo\nbar\nbaz").unwrap();
    let (w, cx) = start(cx, &[&file]);
    cx.simulate_keystrokes("shift-right shift-right ctrl-shift-down");
    if w.read_with(cx, |w, _| w.selected().len()) == 1 { w.update_in(cx, |w, window, cx| w.run(&Run(Command::CursorBelow), window, cx)); }
    assert_eq!(w.read_with(cx, |w, _| w.selected()), ["fo", ""]);
    cx.simulate_keystrokes("cmd-x");
    assert_eq!(text(&w, cx), "o\nbar\nbaz");
    assert_eq!(cx.read_from_clipboard().and_then(|item| item.text()).as_deref(), Some("fo"));
}
