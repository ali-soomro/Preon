//! Talks to language servers. Each runs as its own process, so a crash or a hang there
//! can't take the editor down. Nothing here blocks the caller.

use editor_core::{Change, Position, Rope};
use serde_json::{Value, json};
use std::{
    ffi::OsStr,
    io::{self, BufRead, BufReader, Read, Write},
    ops::Range,
    os::unix::process::CommandExt,
    path::{Path, PathBuf},
    process::{Command, Stdio},
    sync::{
        Arc, Mutex,
        atomic::{AtomicU64, Ordering},
        mpsc::{Sender, channel},
    },
    thread,
    time::{Duration, Instant},
};
use url::Url;

#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord)]
pub enum Severity {
    Error,
    Warning,
    Info,
}

#[derive(Clone, Debug, PartialEq)]
pub struct Diagnostic {
    pub range: Range<Position>,
    pub severity: Severity,
    pub message: String,
}

#[derive(Clone, Debug, PartialEq)]
pub struct TextEdit {
    pub range: Range<Position>,
    pub text: String,
}

#[derive(Clone, Debug, PartialEq)]
pub struct Completion {
    pub label: String,
    pub detail: String,
    pub filter: String,
    sort: String,
    /// What to insert. Without a range, it replaces the word before the cursor.
    pub text: String,
    pub range: Option<Range<Position>>,
    /// Lines after the first one are indented already. Otherwise that's up to the editor.
    pub as_is: bool,
    /// Changes elsewhere in the file, such as a new `#include`.
    pub extra: Vec<TextEdit>,
}

#[derive(Clone, Debug, PartialEq)]
pub struct Location {
    pub path: PathBuf,
    pub range: Range<Position>,
}

#[derive(Debug)]
pub enum Event {
    /// The server finished starting.
    Ready,
    Diagnostics { path: PathBuf, version: Option<u64>, items: Vec<Diagnostic> },
    /// The answer to the request with this id.
    Response { id: u64, result: Result<Value, String> },
    /// The server stopped. Includes the last lines it logged.
    Exited(String),
}

/// What happened to a file on disk, numbered as in the protocol.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum FileChange {
    Added = 1,
    Changed = 2,
    Removed = 3,
}

enum Outgoing {
    Message(Value),
    /// Built on the writing thread, because it holds a whole file.
    Large(Box<dyn FnOnce() -> Value + Send>),
    /// The server answered `initialize`, so everything held back can go out.
    Initialized,
    Quit,
}

pub struct Client {
    outgoing: Sender<Outgoing>,
    next_id: AtomicU64,
    /// The server and what it started. `None` once it's gone, because then the number could mean
    /// something else.
    group: Arc<Mutex<Option<i32>>>,
}

const INITIALIZE: u64 = 0;

impl Client {
    /// Starts a server for the project at `root`. `on_event` is called from another thread.
    pub fn start(
        program: impl AsRef<OsStr>,
        args: &[String],
        search_path: &OsStr,
        root: &Path,
        settings: Value,
        on_event: impl Fn(Event) + Send + Sync + 'static,
    ) -> io::Result<Client> {
        let mut child = Command::new(program)
            .args(args)
            .env("PATH", search_path)
            .current_dir(root)
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::piped())
            .process_group(0)
            .spawn()?;
        let mut stdin = child.stdin.take().unwrap();
        let stdout = child.stdout.take().unwrap();
        let stderr = child.stderr.take().unwrap();
        let group = Arc::new(Mutex::new(Some(child.id() as i32)));
        let (outgoing, messages) = channel();

        // Keeping the log drained matters: a server blocks once its log pipe fills up.
        let log = Arc::new(Mutex::new(Vec::<String>::new()));
        // Closed once both of the server's outputs are.
        let (reading, closed) = channel::<()>();
        thread::spawn({
            let (log, reading) = (log.clone(), reading.clone());
            move || {
                let _reading = reading;
                let mut stderr = BufReader::new(stderr);
                let mut line = Vec::new();
                // Endless lines are kept in pieces, so they can't fill up the memory.
                while stderr.by_ref().take(64 << 10).read_until(b'\n', &mut line).is_ok_and(|n| n > 0) {
                    let mut log = log.lock().unwrap();
                    if log.len() == 20 {
                        log.remove(0);
                    }
                    log.push(String::from_utf8_lossy(&line).trim_end().to_string());
                    line.clear();
                }
            }
        });

        let root_uri = uri(root);
        let initialize = json!({
            "jsonrpc": "2.0", "id": INITIALIZE, "method": "initialize",
            "params": {
                "processId": std::process::id(),
                "rootUri": root_uri,
                "workspaceFolders": [{ "uri": root_uri, "name": "project" }],
                "initializationOptions": {},
                "capabilities": {
                    "general": { "positionEncodings": ["utf-16"] },
                    "workspace": { "configuration": true, "workspaceFolders": true },
                    "textDocument": {
                        "synchronization": { "didSave": true },
                        "publishDiagnostics": { "versionSupport": true },
                        "completion": {
                            "completionItem": { "snippetSupport": false, "insertTextModeSupport": { "valueSet": [1, 2] } },
                            "insertTextMode": 2
                        },
                        "hover": { "contentFormat": ["plaintext", "markdown"] },
                        "definition": { "linkSupport": true },
                        "rename": {}, "formatting": {}
                    }
                }
            }
        });

        // Writing happens on its own thread, so a stuck server can't block typing.
        thread::spawn(move || {
            let mut held = Some(Vec::new());
            if write_message(&mut stdin, &initialize).is_err() {
                return;
            }
            for message in messages {
                let message = match message {
                    Outgoing::Large(build) => Outgoing::Message(build()),
                    message => message,
                };
                let sent = match message {
                    Outgoing::Large(_) => unreachable!("built above"),
                    // Answers to the server may go out early. The rest must wait.
                    Outgoing::Message(value) if value.get("method").is_some() && held.is_some() => {
                        held.as_mut().unwrap().push(value);
                        Ok(())
                    }
                    Outgoing::Message(value) => write_message(&mut stdin, &value),
                    Outgoing::Initialized => {
                        let hello = json!({ "jsonrpc": "2.0", "method": "initialized", "params": {} });
                        std::iter::once(hello)
                            .chain(held.take().into_iter().flatten())
                            .try_for_each(|value| write_message(&mut stdin, &value))
                    }
                    Outgoing::Quit => {
                        let _ = write_message(&mut stdin, &json!({ "jsonrpc": "2.0", "id": u32::MAX, "method": "shutdown" }));
                        let _ = write_message(&mut stdin, &json!({ "jsonrpc": "2.0", "method": "exit" }));
                        return;
                    }
                };
                if sent.is_err() {
                    return;
                }
            }
        });

        let (on_event, problem) = (Arc::new(on_event), Arc::new(Mutex::new(None)));
        thread::spawn({
            let (outgoing, group, on_event, problem) = (outgoing.clone(), group.clone(), on_event.clone(), problem.clone());
            move || {
                let _reading = reading;
                let mut stdout = BufReader::new(stdout);
                let ended = loop {
                    match read_message(&mut stdout) {
                        Ok(Some(message)) => {
                            if let Err(error) = receive(message, &settings, &outgoing, &*on_event) {
                                break Some(error);
                            }
                        }
                        Ok(None) => break None,
                        Err(error) => break Some(error.to_string()),
                    }
                };
                *problem.lock().unwrap() = ended;
                end(&group);
            }
        });

        thread::spawn({
            let (outgoing, group) = (outgoing.clone(), group.clone());
            move || {
                let _ = child.wait();
                // What the server started can outlive it. Also if it was stopped, because what it was
                // just starting can be missed then.
                end(&group);
                *group.lock().unwrap() = None;
                // For its last words, but not for long, because something else can keep them open.
                let _ = closed.recv_timeout(Duration::from_secs(1));
                // Also lets go of what was held back.
                let _ = outgoing.send(Outgoing::Quit);
                let mut log = log.lock().unwrap().clone();
                log.extend(problem.lock().unwrap().take());
                on_event(Event::Exited(log.join("\n")));
            }
        });

        Ok(Client { outgoing, next_id: AtomicU64::new(INITIALIZE + 1), group })
    }

    fn notify(&self, method: &str, params: Value) {
        // Fails only if the server is gone, which `Event::Exited` reports.
        let _ = self.outgoing.send(Outgoing::Message(json!({ "jsonrpc": "2.0", "method": method, "params": params })));
    }

    fn request(&self, method: &str, params: Value) -> u64 {
        let id = self.next_id.fetch_add(1, Ordering::Relaxed);
        let _ = self.outgoing.send(Outgoing::Message(json!({ "jsonrpc": "2.0", "id": id, "method": method, "params": params })));
        id
    }

    pub fn did_open(&self, path: &Path, language: &'static str, version: u64, text: Rope) {
        let uri = uri(path);
        let _ = self.outgoing.send(Outgoing::Large(Box::new(move || {
            json!({ "jsonrpc": "2.0", "method": "textDocument/didOpen", "params": { "textDocument": {
                "uri": uri, "languageId": language, "version": version, "text": text.to_string() } } })
        })));
    }
    pub fn did_change(&self, path: &Path, version: u64, changes: &[Change]) {
        let changes: Vec<Value> = changes
            .iter()
            .map(|change| json!({ "range": range_json(&(change.start..change.end)), "text": change.text }))
            .collect();
        self.notify("textDocument/didChange", json!({
            "textDocument": { "uri": uri(path), "version": version }, "contentChanges": changes }));
    }
    /// The same, with the whole text.
    pub fn did_replace(&self, path: &Path, version: u64, text: Rope) {
        let uri = uri(path);
        let _ = self.outgoing.send(Outgoing::Large(Box::new(move || {
            json!({ "jsonrpc": "2.0", "method": "textDocument/didChange", "params": {
                "textDocument": { "uri": uri, "version": version }, "contentChanges": [{ "text": text.to_string() }] } })
        })));
    }
    pub fn did_save(&self, path: &Path) {
        self.notify("textDocument/didSave", json!({ "textDocument": { "uri": uri(path) } }));
    }
    pub fn did_close(&self, path: &Path) {
        self.notify("textDocument/didClose", json!({ "textDocument": { "uri": uri(path) } }));
    }
    /// Servers remember what's in a folder, and don't look again unless they're told.
    pub fn files_changed(&self, changes: &[(PathBuf, FileChange)]) {
        let changes: Vec<Value> = changes.iter().map(|(path, change)| json!({ "uri": uri(path), "type": *change as u8 })).collect();
        if !changes.is_empty() {
            self.notify("workspace/didChangeWatchedFiles", json!({ "changes": changes }));
        }
    }

    /// The server asks for the settings again, and starts over with what it knows of the project.
    pub fn settings_changed(&self) {
        self.notify("workspace/didChangeConfiguration", json!({ "settings": null }));
    }

    // Each request returns an id. The answer arrives later as `Event::Response`.

    pub fn completion(&self, path: &Path, at: Position) -> u64 {
        self.request("textDocument/completion", at_json(path, at))
    }
    pub fn hover(&self, path: &Path, at: Position) -> u64 {
        self.request("textDocument/hover", at_json(path, at))
    }
    pub fn definition(&self, path: &Path, at: Position) -> u64 {
        self.request("textDocument/definition", at_json(path, at))
    }
    pub fn rename(&self, path: &Path, at: Position, name: &str) -> u64 {
        let mut params = at_json(path, at);
        params["newName"] = json!(name);
        self.request("textDocument/rename", params)
    }
    pub fn formatting(&self, path: &Path, tab_size: usize, spaces: bool) -> u64 {
        self.request("textDocument/formatting", json!({
            "textDocument": { "uri": uri(path) },
            "options": { "tabSize": tab_size, "insertSpaces": spaces } }))
    }
}

impl Drop for Client {
    fn drop(&mut self) {
        let _ = self.outgoing.send(Outgoing::Quit);
        let group = self.group.clone();
        // Give it a moment to leave politely, without holding up the editor.
        thread::spawn(move || {
            let deadline = Instant::now() + Duration::from_secs(2);
            while Instant::now() < deadline {
                if group.lock().unwrap().is_none() {
                    return;
                }
                thread::sleep(Duration::from_millis(20));
            }
            end(&group);
        });
    }
}

fn end(group: &Mutex<Option<i32>>) {
    if let Some(group) = *group.lock().unwrap() {
        kill_group(group);
    }
}

/// Stops a program that has a process group of its own, and everything it started.
pub fn kill_group(group: i32) {
    unsafe extern "C" {
        fn kill(pid: i32, signal: i32) -> i32;
    }
    // SAFETY: a plain system call.
    unsafe { kill(-group, 9) };
}

/// Fails if the server says it can't start.
fn receive(message: Value, settings: &Value, outgoing: &Sender<Outgoing>, on_event: &impl Fn(Event)) -> Result<(), String> {
    let method = message["method"].as_str();
    match (method, message.get("id")) {
        // The server asks us something. It must always get an answer.
        (Some(method), Some(id)) => {
            let result = match method {
                "workspace/configuration" => {
                    let items = message["params"]["items"].as_array().cloned().unwrap_or_default();
                    items
                        .iter()
                        .map(|item| {
                            let section = item["section"].as_str().unwrap_or("");
                            section.split('.').filter(|part| !part.is_empty()).fold(settings, |value, part| &value[part]).clone()
                        })
                        .collect()
                }
                "workspace/applyEdit" => json!({ "applied": false }),
                _ => Value::Null,
            };
            let _ = outgoing.send(Outgoing::Message(json!({ "jsonrpc": "2.0", "id": id, "result": result })));
        }
        (Some("textDocument/publishDiagnostics"), None) => {
            let params = &message["params"];
            let Some(path) = params["uri"].as_str().and_then(path) else { return Ok(()) };
            let items = params["diagnostics"].as_array().into_iter().flatten().filter_map(diagnostic).collect();
            on_event(Event::Diagnostics { path, version: params["version"].as_u64(), items });
        }
        (Some(_), None) => {}
        (None, _) => {
            let result = match message.get("error") {
                Some(error) => Err(error["message"].as_str().unwrap_or("unknown error").to_string()),
                None => Ok(message["result"].clone()),
            };
            match message["id"].as_u64() {
                Some(INITIALIZE) => {
                    result?;
                    let _ = outgoing.send(Outgoing::Initialized);
                    on_event(Event::Ready);
                }
                Some(id) => on_event(Event::Response { id, result }),
                None => {}
            }
        }
    }
    Ok(())
}

fn write_message(out: &mut impl Write, message: &Value) -> io::Result<()> {
    let body = message.to_string();
    write!(out, "Content-Length: {}\r\n\r\n{body}", body.len())?;
    out.flush()
}

/// `None` once the server closes its output.
fn read_message(input: &mut impl BufRead) -> io::Result<Option<Value>> {
    let invalid = |why: &str| io::Error::new(io::ErrorKind::InvalidData, why.to_string());
    let mut length = None;
    loop {
        let mut line = String::new();
        if input.by_ref().take(8 << 10).read_line(&mut line)? == 0 {
            return Ok(None);
        }
        if line.len() == 8 << 10 {
            return Err(invalid("the server sent something that isn't a message"));
        }
        let line = line.trim_end();
        if line.is_empty() {
            break;
        }
        if let Some((name, value)) = line.split_once(':')
            && name.eq_ignore_ascii_case("content-length")
        {
            length = value.trim().parse::<usize>().ok();
        }
    }
    let length = length.ok_or_else(|| invalid("the server sent a message without a length"))?;
    if length > 256 << 20 {
        return Err(invalid("the server sent an unreasonably large message"));
    }
    let mut body = vec![0; length];
    input.read_exact(&mut body)?;
    // One that can't be read, such as with half an emoji in it, doesn't affect the next.
    Ok(Some(serde_json::from_slice(&body).unwrap_or(Value::Null)))
}

// ---- Turning JSON into our types. Anything malformed is skipped, never a crash. ----

fn uri(path: &Path) -> String {
    Url::from_file_path(path).map(String::from).unwrap_or_default()
}
fn path(uri: &str) -> Option<PathBuf> {
    Url::parse(uri).ok()?.to_file_path().ok()
}
fn at_json(path: &Path, at: Position) -> Value {
    json!({ "textDocument": { "uri": uri(path) }, "position": { "line": at.line, "character": at.utf16 } })
}
fn range_json(range: &Range<Position>) -> Value {
    json!({ "start": { "line": range.start.line, "character": range.start.utf16 },
            "end": { "line": range.end.line, "character": range.end.utf16 } })
}
fn position(value: &Value) -> Option<Position> {
    Some(Position { line: value["line"].as_u64()? as usize, utf16: value["character"].as_u64()? as usize })
}
fn range(value: &Value) -> Option<Range<Position>> {
    Some(position(&value["start"])?..position(&value["end"])?)
}
fn diagnostic(value: &Value) -> Option<Diagnostic> {
    Some(Diagnostic {
        range: range(&value["range"])?,
        severity: match value["severity"].as_u64() {
            Some(1) | None => Severity::Error,
            Some(2) => Severity::Warning,
            _ => Severity::Info,
        },
        message: value["message"].as_str()?.to_string(),
    })
}

/// `None` if one of them is malformed. They belong together, so the others can't be used either.
pub fn text_edits(value: &Value) -> Option<Vec<TextEdit>> {
    if value.is_null() {
        return Some(vec![]);
    }
    let edit = |value: &Value| Some(TextEdit { range: range(&value["range"])?, text: value["newText"].as_str()?.to_string() });
    value.as_array()?.iter().map(edit).collect()
}

pub fn completions(value: &Value) -> Vec<Completion> {
    let items = value.as_array().or_else(|| value["items"].as_array());
    let mut completions: Vec<Completion> = items
        .into_iter()
        .flatten()
        .filter_map(|item| {
            let label = item["label"].as_str()?.trim().to_string();
            let edit = &item["textEdit"];
            let range = range(&edit["range"]).or_else(|| range(&edit["insert"]));
            if !edit.is_null() && (range.is_none() || !edit["newText"].is_string()) {
                return None;
            }
            let text = edit["newText"].as_str().or(item["insertText"].as_str()).unwrap_or(&label).to_string();
            Some(Completion {
                // For an import that's added, this says from where.
                detail: item["labelDetails"]["description"].as_str().or(item["detail"].as_str()).unwrap_or("").to_string(),
                filter: item["filterText"].as_str().unwrap_or(&label).to_string(),
                sort: item["sortText"].as_str().unwrap_or(&label).to_string(),
                range,
                as_is: item["insertTextMode"] == 1,
                extra: text_edits(&item["additionalTextEdits"])?,
                text,
                label,
            })
        })
        .collect();
    completions.sort_by(|a, b| a.sort.cmp(&b.sort));
    completions
}

pub fn hover_text(value: &Value) -> String {
    fn text(value: &Value) -> String {
        match value {
            Value::String(text) => text.clone(),
            Value::Array(parts) => parts.iter().map(text).collect::<Vec<_>>().join("\n\n"),
            other => other["value"].as_str().unwrap_or("").to_string(),
        }
    }
    text(&value["contents"]).trim().to_string()
}

pub fn locations(value: &Value) -> Vec<Location> {
    let one = |value: &Value| {
        let uri = value["uri"].as_str().or(value["targetUri"].as_str())?;
        let range = range(&value["range"]).or_else(|| range(&value["targetSelectionRange"]))?;
        Some(Location { path: path(uri)?, range })
    };
    match value {
        Value::Array(values) => values.iter().filter_map(one).collect(),
        value => one(value).into_iter().collect(),
    }
}

/// Edits by file, for a rename, as the server lists them, so a file can be there more than once.
/// `None` if it also wants to create, move or delete files, or if part of it is malformed or
/// missing. With each, the version of the text that they're for, if it says.
pub fn workspace_edit(value: &Value) -> Option<Vec<(PathBuf, Option<u64>, Vec<TextEdit>)>> {
    let file = |uri: &str, version: &Value, edits: &Value| Some((path(uri)?, version.as_u64(), text_edits(edits).filter(|_| edits.is_array())?));
    let changes = value["changes"].as_object().into_iter().flatten().map(|(uri, edits)| file(uri, &Value::Null, edits));
    let documents = value["documentChanges"].as_array().into_iter().flatten();
    changes.chain(documents.map(|change| file(change["textDocument"]["uri"].as_str()?, &change["textDocument"]["version"], &change["edits"]))).collect()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn framing_survives_unicode_and_bad_input() {
        let mut bytes = Vec::new();
        let message = json!({ "text": "漢字🙂\r\n" });
        write_message(&mut bytes, &message).unwrap();
        write_message(&mut bytes, &json!(1)).unwrap();
        let mut input = &bytes[..];
        assert_eq!(read_message(&mut input).unwrap(), Some(message));
        assert_eq!(read_message(&mut input).unwrap(), Some(json!(1)));
        assert_eq!(read_message(&mut input).unwrap(), None);
        let endless = "x".repeat(100_000);
        for bad in ["nonsense\r\n\r\n", "Content-Length: 5\r\n\r\n{", "Content-Length: 99999999999999\r\n\r\n", &endless] {
            assert!(read_message(&mut bad.as_bytes()).is_err(), "{bad:?}");
        }
        // One that can't be read doesn't end the conversation.
        let half = r#"{"text":"\ud83d"}"#;
        let bytes = format!("Content-Length: {}\r\n\r\n{half}Content-Length: 1\r\n\r\n2", half.len());
        let mut input = bytes.as_bytes();
        assert_eq!((read_message(&mut input).unwrap(), read_message(&mut input).unwrap()), (Some(Value::Null), Some(json!(2))));
    }

    #[test]
    fn an_import_says_where_it_is_from() {
        let from = |module: &str| json!({ "label": "Counter", "detail": "Auto-import", "labelDetails": { "description": module } });
        let found = completions(&json!([from("collections"), from("typing"), { "label": "x", "detail": "int" }]));
        assert_eq!(found.iter().map(|item| item.detail.as_str()).collect::<Vec<_>>(), ["collections", "typing", "int"]);
    }

    #[test]
    fn malformed_answers_are_skipped() {
        for value in [json!(null), json!(3), json!([{}, 1, null]), json!({ "items": [{ "label": 4 }] })] {
            assert!(completions(&value).is_empty());
            assert!(locations(&value).is_empty());
            assert!(text_edits(&value).is_none_or(|edits| edits.is_empty()));
            hover_text(&value);
        }
        // Only a part of what belongs together could delete text without putting the new text in.
        let range = json!({ "start": { "line": 0, "character": 0 }, "end": { "line": 0, "character": 3 } });
        let (good, bad) = (json!({ "range": range, "newText": "" }), json!({ "range": range, "newText": 5 }));
        for (edits, count) in [(json!(null), Some(0)), (json!([good]), Some(1)), (json!([good, bad]), None)] {
            assert_eq!(text_edits(&edits).map(|edits| edits.len()), count);
            let items = json!([{ "label": "a", "additionalTextEdits": edits }, { "label": "b" }]);
            assert_eq!(completions(&items).len(), 1 + count.is_some() as usize);
            // Here, leaving some out isn't the same as none.
            for files in [json!({ "changes": { "file:///x": edits } }), json!({ "documentChanges": [{ "textDocument": { "uri": "file:///x" }, "edits": edits }] })] {
                assert_eq!(workspace_edit(&files).is_some(), count == Some(1));
            }
        }
        assert!(completions(&json!([{ "label": "a", "textEdit": bad }, { "label": "a", "textEdit": { "newText": "a" } }])).is_empty());
        assert!(workspace_edit(&json!({ "documentChanges": [{ "kind": "delete", "uri": "file:///x" }] })).is_none());
    }
}
