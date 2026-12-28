//! Runs against the real clangd that comes with Xcode.

use editor_core::{Document, Edit};
use editor_lsp::*;
use serde_json::{Value, json};
use std::{path::PathBuf, sync::mpsc::{Receiver, channel}, time::{Duration, Instant}};

const WAIT: Duration = Duration::from_secs(20);

fn path_var() -> std::ffi::OsString { std::env::var_os("PATH").unwrap() }

struct Session { client: Client, events: Receiver<Event>, path: PathBuf, document: Document }

fn open(name: &str, text: &str) -> Session {
    let folder = std::env::temp_dir().join(format!("editor-lsp-{}-{name}", std::process::id()));
    std::fs::create_dir_all(&folder).unwrap();
    let folder = folder.canonicalize().unwrap();
    let path = folder.join("main 漢.cpp");
    std::fs::write(&path, text).unwrap();
    let (send, events) = channel();
    let client = Client::start("/usr/bin/clangd", &[], &path_var(), &folder, json!({}), move |event| { let _ = send.send(event); }).unwrap();
    client.did_open(&path, "cpp", 0, text.into());
    Session { client, events, path, document: Document::new(text) }
}

impl Session {
    fn response(&self, wanted: u64) -> Value {
        let deadline = Instant::now() + WAIT;
        loop {
            match self.events.recv_timeout(deadline - Instant::now()).expect("no answer in time") {
                Event::Response { id, result } if id == wanted => return result.unwrap(),
                Event::Exited(log) => panic!("clangd stopped: {log}"),
                _ => {}
            }
        }
    }
    fn diagnostics(&self, wanted: u64) -> Vec<Diagnostic> {
        let deadline = Instant::now() + WAIT;
        loop {
            if let Event::Diagnostics { path, version, items } = self.events.recv_timeout(deadline - Instant::now()).expect("no diagnostics in time")
                && path == self.path && version == Some(wanted) { return items; }
        }
    }
    fn at(&self, needle: &str) -> editor_core::Position {
        let text = self.document.slice(0..self.document.len());
        self.document.position(text.find(needle).unwrap())
    }
    fn apply(&mut self, edits: &[TextEdit]) {
        let edits = edits.iter().map(|e| Edit { range: self.document.offset(e.range.start)..self.document.offset(e.range.end), text: e.text.clone() }).collect();
        self.document.edit(edits);
        self.client.did_change(&self.path, self.document.version(), &self.document.take_changes());
    }
    fn text(&self) -> String { self.document.slice(0..self.document.len()) }
}

#[test]
fn errors_appear_and_clear_as_you_edit() {
    // The emoji checks that both sides count columns the same way.
    let mut s = open("errors", "int main() { const char* s = \"🙂\"; return misspelt; }\n");
    let found = s.diagnostics(0);
    let error = found.iter().find(|d| d.severity == Severity::Error).expect("an error");
    assert!(error.message.contains("misspelt"), "{error:?}");
    let range = s.document.offset(error.range.start)..s.document.offset(error.range.end);
    assert_eq!(s.document.slice(range.clone()), "misspelt");
    let edit = TextEdit { range: error.range.clone(), text: "0".into() };
    s.apply(&[edit]);
    let version = s.document.version();
    assert!(s.diagnostics(version).iter().all(|d| d.severity != Severity::Error));
}

#[test]
fn completion_hover_definition_rename_and_format() {
    let mut s = open("features", "struct Point { int width; int height; };\nint area(Point p) { return p.width * p.height; }\nint main() { Point q; q.wi; return area(q); }\n");
    let mut at = s.at("wi;");
    at.utf16 += 2;
    let items = completions(&s.response(s.client.completion(&s.path, at)));
    let item = items.iter().find(|c| c.label.contains("width")).expect("width offered").clone();
    s.apply(&[TextEdit { range: item.range.unwrap(), text: item.text }]);
    assert!(s.text().contains("q.width;"), "{}", s.text());

    assert!(hover_text(&s.response(s.client.hover(&s.path, s.at("area(q)")))).contains("area"));

    let found = locations(&s.response(s.client.definition(&s.path, s.at("area(q)"))));
    assert_eq!(found[0].path, s.path);
    assert_eq!(found[0].range.start, s.at("area(Point"));

    let files = workspace_edit(&s.response(s.client.rename(&s.path, s.at("area(q)"), "size"))).unwrap();
    s.apply(&files.iter().find(|(path, ..)| *path == s.path).unwrap().2);
    assert!(s.text().contains("int size(Point p)") && s.text().contains("return size(q)"), "{}", s.text());

    let edits = text_edits(&s.response(s.client.formatting(&s.path, 4, true))).unwrap();
    assert!(!edits.is_empty());
    s.apply(&edits);
    assert!(s.text().contains("struct Point {\n"), "{}", s.text());
}

#[test]
fn a_server_that_dies_is_reported() {
    let (send, events) = channel();
    let args = ["-c".to_string(), "echo went wrong >&2; exit 3".to_string()];
    let _client = Client::start("/bin/sh", &args, &path_var(), &std::env::temp_dir(), json!({}), move |e| { let _ = send.send(e); }).unwrap();
    match events.recv_timeout(WAIT).unwrap() { Event::Exited(log) => assert!(log.contains("went wrong")), other => panic!("{other:?}") }
    assert!(Client::start("/no/such/server", &[], &path_var(), &std::env::temp_dir(), json!({}), |_| {}).is_err());
}

#[test]
fn a_server_that_leaves_something_running_is_reported_too() {
    let (send, events) = channel();
    let args = ["-c".to_string(), "sleep 60 & echo $! >&2; exit 3".to_string()];
    let _client = Client::start("/bin/sh", &args, &path_var(), &std::env::temp_dir(), json!({}), move |e| { let _ = send.send(e); }).unwrap();
    let Event::Exited(log) = events.recv_timeout(WAIT).unwrap() else { panic!() };
    // And what it left is gone.
    let running = std::process::Command::new("/bin/ps").args(["-o", "stat=", "-p", log.trim()]).output().unwrap().stdout;
    assert!(running.is_empty() || running.starts_with(b"Z"), "{log}: {}", String::from_utf8_lossy(&running));
}

/// Such as a helper in a session of its own, which can't be stopped with the server.
#[test]
fn a_server_whose_output_stays_open_is_reported_too() {
    let (send, events) = channel();
    let script = "import subprocess, sys; print(subprocess.Popen(['sleep', '60'], start_new_session=True).pid, file=sys.stderr); sys.exit('it broke')";
    let _client = Client::start("python3", &["-c".into(), script.into()], &path_var(), &std::env::temp_dir(), json!({}), move |e| { let _ = send.send(e); }).unwrap();
    let Event::Exited(log) = events.recv_timeout(WAIT).expect("the end") else { panic!() };
    let (helper, reason) = log.split_once('\n').unwrap();
    assert_eq!(reason, "it broke");
    std::process::Command::new("/bin/kill").arg(helper).status().unwrap();
}

#[test]
fn a_server_that_refuses_to_start_is_reported() {
    let (send, events) = channel();
    let answer = r#"{"jsonrpc":"2.0","id":0,"error":{"code":-32603,"message":"startup failed"}}"#;
    let script = format!("echo reading settings >&2; printf 'Content-Length: {}\\r\\n\\r\\n%s' '{answer}'; sleep 60", answer.len());
    let _client = Client::start("/bin/sh", &["-c".into(), script], &path_var(), &std::env::temp_dir(), json!({}), move |e| { let _ = send.send(e); }).unwrap();
    // The reason comes last, because that's what is shown.
    match events.recv_timeout(WAIT).unwrap() { Event::Exited(log) => assert_eq!(log, "reading settings\nstartup failed"), other => panic!("{other:?}") }
}

#[test]
fn closing_the_client_stops_the_server() {
    let s = open("closing", "int main() {}\n");
    s.diagnostics(0);
    drop(s.client);
    let deadline = Instant::now() + WAIT;
    loop { if let Event::Exited(_) = s.events.recv_timeout(deadline - Instant::now()).expect("clangd kept running") { break } }
}
