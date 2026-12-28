//! The window's state: open files, commands, and conversations with language servers.

use crate::{
    files::{self, Stamp},
    goto::Goto,
    keymap::{self, Command, Run},
    languages::{self, Language},
    look::look,
    problems::{self, ProblemsScreen},
    search::{MAX_MATCHES, Matches, Search},
    session::{SavedTab, Session, Store},
    settings_screen::{SettingsScreen, SyncStatus, keep_notes, note_save, notice},
    shortcuts_screen::Shortcuts,
    synced::SharedFiles,
    tests_panel::Tests,
};
use editor_core::{Change, Document, Edit, Indent as Indentation, Motion, Position, Selection};
use editor_lsp::{self as lsp, Client, Completion, Event, FileChange, Severity, TextEdit};
use editor_syntax::{Grammar, SyntaxTree, follow};
use futures::{StreamExt, channel::mpsc};
use regex::Regex;
use gpui::{
    App, Bounds, ClipboardItem, Context, EntityInputHandler, FocusHandle, Focusable,
    PathPromptOptions, Pixels, Point, PromptLevel, UTF16Selection, Window, prelude::*,
};
use std::{
    collections::{HashMap, VecDeque},
    sync::{Arc, LazyLock, Mutex},
    time::{Duration, Instant, SystemTime},
    ops::Range,
    path::{Path, PathBuf},
    sync::atomic::{AtomicU64, Ordering},
};

/// Language servers get slow and use a lot of memory above this size.
const MAX_SERVER_BYTES: usize = 20_000_000;

const NONSENSE: &str = "The language server sent changes that don't make sense, so they were ignored";

const CANCELLED: &str = "Cancelled, because something changed while waiting";

const STRAY_RETURNS: &str = "Python support is off, because this file has stray carriage returns (\\r). Remove them to turn it on.";

fn is_python(path: &Path) -> bool {
    languages::for_path(path).is_some_and(|language| language.name == "Python")
}

/// Whether a file is one of a server's language and project.
fn concerns((name, root): &ServerKey, path: &Path) -> bool {
    path.starts_with(root) && languages::for_path(path).is_some_and(|language| language.name == *name)
}

/// Whether there's a carriage return that isn't part of a Windows line ending.
fn has_stray_returns(document: &Document) -> bool {
    let text = document.snapshot();
    let mut start = 0;
    text.chunks().any(|chunk| {
        let next = |at: usize| chunk.as_bytes().get(at).copied().or_else(|| text.get_byte(start + at));
        let found = chunk.match_indices('\r').any(|(at, _)| next(at + 1) != Some(b'\n'));
        start += chunk.len();
        found
    })
}

/// Closing the window, also by quitting with a key, ends this before the editor says it's quitting.
struct KeepsNotes;

impl Drop for KeepsNotes {
    fn drop(&mut self) {
        keep_notes();
    }
}

/// Which screen the window is on. It stays the same when the computer restarts.
fn screen_of(window: &Window, cx: &App) -> Option<String> {
    Some(window.display(cx)?.uuid().ok()?.to_string())
}

/// Whether names can have this character, by the rules of the languages. They allow more than what
/// counts as a word, such as separate accents.
fn is_in_names(c: char) -> bool {
    static PART: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"^[\p{XID_Continue}_]").unwrap());
    PART.is_match(c.encode_utf8(&mut [0; 4]))
}

/// The name touching `at`.
fn name_at(document: &Document, at: usize) -> Range<usize> {
    // Without copying the line, because this runs while you type.
    let text = document.snapshot();
    let here = text.byte_to_char(at);
    let start: usize = text.chars_at(here).reversed().take_while(|c| is_in_names(*c)).map(char::len_utf8).sum();
    let end: usize = text.chars_at(here).take_while(|c| is_in_names(*c)).map(char::len_utf8).sum();
    at - start..at + end
}

/// The usual way to write the same letters (NFKC).
#[cfg(target_os = "macos")]
pub(crate) fn normal(text: &str) -> String {
    use std::ffi::c_void;
    #[repr(C)]
    struct Part {
        start: isize,
        length: isize,
    }
    #[link(name = "CoreFoundation", kind = "framework")]
    unsafe extern "C" {
        fn CFStringCreateMutable(allocator: *const c_void, most: isize) -> *mut c_void;
        fn CFStringAppendCharacters(string: *mut c_void, units: *const u16, count: isize);
        fn CFStringNormalize(string: *mut c_void, form: isize);
        fn CFStringGetLength(string: *const c_void) -> isize;
        fn CFStringGetCharacters(string: *const c_void, part: Part, units: *mut u16);
        fn CFRelease(string: *const c_void);
    }
    const NFKC: isize = 3;
    let units: Vec<u16> = text.encode_utf16().collect();
    // SAFETY: the string is made and released here, and both buffers have the lengths given.
    let units = unsafe {
        let string = CFStringCreateMutable(std::ptr::null(), 0);
        if string.is_null() {
            return text.to_string();
        }
        CFStringAppendCharacters(string, units.as_ptr(), units.len() as isize);
        CFStringNormalize(string, NFKC);
        let mut units = vec![0; CFStringGetLength(string) as usize];
        CFStringGetCharacters(string, Part { start: 0, length: units.len() as isize }, units.as_mut_ptr());
        CFRelease(string);
        units
    };
    String::from_utf16_lossy(&units)
}

#[cfg(not(target_os = "macos"))]
pub(crate) fn normal(text: &str) -> String {
    text.to_string()
}

pub struct Tab {
    pub(crate) id: u64,
    pub(crate) path: Option<PathBuf>,
    pub(crate) document: Document,
    /// In pixels. `f64`, because `f32` can't address every pixel of a huge file.
    pub(crate) scroll: (f64, f64),
    /// Scroll the cursor into view when next drawn.
    pub(crate) reveal: bool,
    /// One for each of `document.marks()`.
    pub(crate) problems: Vec<(Severity, String)>,
    pub(crate) colours: Option<Colours>,
    server: Option<ServerKey>,
    /// The version of the text that its server has.
    sent: u64,
    /// It has no server because of these. Pyright takes them for line endings, so all of its
    /// positions after one would be wrong here.
    stray_returns: bool,
    /// The file on disk as we last read or wrote it.
    pub(crate) disk: Option<Stamp>,
    /// The one that its text was last read from. Your own saves don't change this.
    read: Option<Stamp>,
    /// Its place among the tabs of the last session.
    order: Option<usize>,
    /// Another program has deleted its file, so this is the only copy.
    pub(crate) gone: bool,
    /// Where a save is being written right now.
    pub(crate) saving: Option<PathBuf>,
    /// When the last save began.
    save_began: Option<Instant>,
    close_when_saved: bool,
    /// You made this empty file or typed in it, so it's more than a stand-in for no files.
    wanted: bool,
    /// When you asked to save while a save was running, and the version of the text then. Only one
    /// runs at a time.
    save_again: Option<(SystemTime, u64)>,
}

impl Tab {
    /// Whether closing it would lose something.
    pub(crate) fn is_unsaved(&self) -> bool {
        self.document.is_modified() || self.gone
    }
    pub fn name(&self) -> String {
        let name = self.path.as_ref().and_then(|path| path.file_name());
        name.map_or("untitled".into(), |name| name.to_string_lossy().into_owned())
    }
    pub(crate) fn text(&self) -> String {
        self.document.slice(0..self.document.len())
    }
    fn clear_problems(&mut self) {
        self.problems.clear();
        self.document.set_marks(vec![]);
    }
    /// For when there's none that could do what you ask for.
    fn why_no_server(&self) -> String {
        match self.path.as_deref().and_then(languages::for_path) {
            // The message always says so.
            _ if self.stray_returns => String::new(),
            None => "There's no language server for this file".into(),
            Some(language) if self.document.len() > MAX_SERVER_BYTES => format!("This file is too big for the {} language server", language.name),
            Some(language) if language.program().is_none() => language.missing(),
            Some(language) => format!("The {} language server isn't running", language.name),
        }
    }
    /// Why a rename can't be made here, if so.
    fn refuses(&self, edits: &[TextEdit], name: &str, asked: SystemTime, found: Option<Option<Stamp>>) -> Option<&'static str> {
        let document = &self.document;
        let python = self.path.as_deref().is_some_and(is_python);
        if python && has_stray_returns(document) {
            return Some("has stray carriage returns (\\r)");
        }
        // The file may have changed since the language server read it.
        let there = |edit: &Edit| {
            // The whole name, and not part of a longer one.
            let found = name_at(document, edit.range.start);
            let text = document.slice(found.clone());
            // Python also takes other ways to write the same letters, such as an e with a
            // separate accent.
            found == edit.range && (text == name || python && normal(&text) == normal(name))
        };
        // Also if it's open here with what was in it before.
        let changed = self.read.is_some_and(|read| read.changed_after(asked))
            || self.saving.is_none() && found.is_some_and(|found| found != self.disk);
        let fits = edits_in(document, edits).is_some_and(|edits| edits.iter().all(there));
        (changed || !fits).then_some("changed meanwhile")
    }
}

/// A server's edits as places in the text, in order. `None` if they don't make sense together.
fn edits_in(document: &Document, edits: &[TextEdit]) -> Option<Vec<Edit>> {
    let place = |edit: &TextEdit| document.offset_in_ending(edit.range.start)..document.offset_in_ending(edit.range.end);
    let mut edits: Vec<Edit> = edits.iter().map(|edit| Edit { range: place(edit), text: edit.text.clone() }).collect();
    edits.sort_by_key(|edit| (edit.range.start, edit.range.end));
    let valid = edits.iter().all(|edit| edit.range.start <= edit.range.end)
        && edits.windows(2).all(|pair| pair[0].range.end <= pair[1].range.start);
    valid.then_some(edits)
}

/// A file's syntax tree. After an edit, the old tree is shifted to fit and stays in use until
/// the background parse is done.
pub(crate) struct Colours {
    /// Tells a parse for these colours from one for colours they replaced.
    id: u64,
    pub(crate) grammar: &'static Grammar,
    pub(crate) tree: Option<SyntaxTree>,
    /// Edits made since the running parse started, if one is running.
    parsing: Option<Vec<Change>>,
    outdated: bool,
}

impl Colours {
    /// The tree, once it's for the text as it is now, and what tells it from other ones.
    pub(crate) fn current(&self) -> Option<(u64, &SyntaxTree)> {
        self.tree.as_ref().filter(|_| !self.outdated && self.parsing.is_none()).map(|tree| (self.id, tree))
    }
}

/// The find bar. It keeps its contents while closed, so find next still works.
pub(crate) struct Find {
    pub(crate) open: bool,
    pub(crate) replacing: bool,
    /// Which box has the keyboard: 0 for find, 1 for replace, `None` for the editor.
    pub(crate) focus: Option<usize>,
    pub(crate) boxes: [Document; 2],
    pub(crate) options: Search,
    pub(crate) matches: Matches,
    pub(crate) error: Option<String>,
    /// What `matches` describes, and what's being searched right now.
    found: Option<Searched>,
    running: bool,
    /// Where to go once the search is done, and the tab and the value of `Workspace::acts` when you
    /// asked.
    jump: Option<(Jump, u64, u64)>,
    /// Where the cursor was when you started typing the query.
    origin: usize,
}

type Searched = (u64, u64, Search);

#[derive(Clone, Copy, PartialEq)]
enum Jump {
    /// To the first match from where you started, while typing the query.
    First,
    Next,
    Previous,
    All,
}

/// Screens that open like a file, but aren't one.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub(crate) enum Page {
    Shortcuts,
    Settings,
    Problems,
}

type ServerKey = (&'static str, PathBuf);

/// A file, the changes that a rename makes there, and what's on disk if that isn't what the tab had.
type Renamed = (PathBuf, Vec<TextEdit>, Option<Option<Stamp>>);

struct Server {
    /// Tells apart events from this server and one it replaced.
    generation: u64,
    started: SystemTime,
    client: Option<Client>,
    /// Its files as they were on disk when last looked at, once that's done.
    files: Option<languages::Files>,
    /// They may have changed since, and they're being looked at right now.
    outdated: bool,
    looking: bool,
}

impl Server {
    fn new(generation: u64, client: Option<Client>) -> Self {
        Server { generation, started: SystemTime::now(), client, files: None, outdated: true, looking: false }
    }
}

enum Ask {
    Completion,
    Hover,
    Definition,
    /// Holds the name it had.
    /// The old name, and when you asked.
    Rename(String, SystemTime),
    Format,
}

struct Pending {
    ask: Ask,
    tab: u64,
    /// The value of `Workspace::edits` when asked. Answers about older text are dropped.
    edits: u64,
    /// The value of `Workspace::acts` when asked.
    acts: u64,
    cursor: Position,
}

/// Something in the list of completions, and what taking it does.
#[derive(Clone)]
pub(crate) struct Offer {
    pub(crate) item: Completion,
    /// What it replaces: from this offset, to this many bytes after the cursor.
    /// Typing happens at the cursor, so both stay correct while the list is open.
    replaces: Option<(usize, usize)>,
    /// Its changes elsewhere: as offsets if before the cursor, or distances if after.
    extra: Vec<(bool, Edit)>,
}

impl Offer {
    /// Whether it's the same one in a later answer. Two can look the same and still differ in what
    /// they replace or import, but if all of this is the same, so is the text after either of them.
    fn is_like(&self, other: &Offer) -> bool {
        let (this, that) = (&self.item, &other.item);
        (&this.label, &this.detail, &this.text) == (&that.label, &that.detail, &that.text) && self.replaces == other.replaces && self.extra == other.extra
    }
}

pub(crate) struct Popup {
    items: Vec<Offer>,
    /// Where what it's about starts, and how much text there was after the cursor. It only fits
    /// while all changes are between these.
    start: usize,
    rest: usize,
    /// Indices into `items` that match what's typed.
    pub(crate) shown: Vec<usize>,
    /// How each of those fits.
    fits: Vec<Fit>,
    pub(crate) selected: usize,
    /// Part of a word was typed since it opened, or before.
    begun: bool,
    /// You moved in it. Otherwise it only offers something, and must not get in the way of
    /// starting a new line.
    moved: bool,
    /// You asked for this list. It didn't open by itself.
    asked: bool,
    /// You've deleted part of the word since, so a name that you've typed in full can be missing.
    older: bool,
}

/// How a name fits what you've typed, the best first. The exact name has to come before others, or
/// Enter would turn `node` into `Node`.
#[derive(Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
enum Fit {
    Same,
    /// The same but for capitals.
    SameLetters,
    GoesOn,
    GoesOnInOtherCapitals,
    /// Only has the letters in this order.
    InOrder,
}

/// Words of C++ itself that can be typed in full before the end of a line.
const CPP_WORDS: &[&str] = &[
    "auto", "bool", "break", "case", "catch", "char", "class", "const", "constexpr", "continue", "default", "delete", "do", "double", "else",
    "enum", "false", "final", "float", "for", "if", "inline", "int", "long", "mutable", "namespace", "new", "noexcept", "nullptr", "operator",
    "override", "private", "protected", "public", "return", "short", "signed", "sizeof", "static", "struct", "switch", "template", "this",
    "throw", "true", "try", "typename", "union", "unsigned", "using", "virtual", "void", "volatile", "while",
];

impl Fit {
    fn of(name: &str, typed: &str) -> Option<Fit> {
        if name.starts_with(typed) {
            return Some(if name == typed { Fit::Same } else { Fit::GoesOn });
        }
        let (name, typed) = (name.to_lowercase(), typed.to_lowercase());
        if name.starts_with(&typed) {
            return Some(if name == typed { Fit::SameLetters } else { Fit::GoesOnInOtherCapitals });
        }
        let mut letters = name.chars();
        typed.chars().all(|c| letters.any(|l| l == c)).then_some(Fit::InOrder)
    }
}

impl Popup {
    /// Whether taking what's selected would leave the text as it is.
    fn changes_nothing(&self, typed: &str) -> bool {
        let Offer { item, replaces, extra } = self.item(self.selected);
        item.text == typed && extra.is_empty() && replaces.is_none_or(|(_, after)| after == 0)
    }

    pub(crate) fn item(&self, row: usize) -> &Offer {
        &self.items[self.shown[row]]
    }
}

pub struct Workspace {
    pub(crate) focus: FocusHandle,
    pub(crate) tabs: Vec<Tab>,
    pub(crate) active: usize,
    next_id: u64,
    edits: u64,
    /// Goes up with everything you do, so that a file that opens late doesn't get in the way.
    pub(crate) acts: u64,
    pub(crate) message: String,
    pub(crate) popup: Option<Popup>,
    pub(crate) hover: Option<String>,
    /// The new name being typed for a rename, and the place and version of the text where the
    /// rename was started.
    pub(crate) rename: Option<(Document, (Position, u64))>,
    pub(crate) find: Find,
    pub(crate) goto: Option<Goto>,
    pub(crate) tests: Tests,
    pub(crate) shortcuts: Option<Shortcuts>,
    pub(crate) problems_screen: Option<ProblemsScreen>,
    pub(crate) settings: Option<SettingsScreen>,
    pub(crate) sync: SyncStatus,
    /// The screen that's in front of the files, if any.
    pub(crate) front: Option<Page>,
    pub(crate) changing_shortcut: bool,
    pub(crate) marked: Option<Range<usize>>,
    /// Where that text starts at every cursor, the first one included.
    marked_at: Vec<usize>,
    /// You asked for completions of the word that begins here in this tab, instead of the list
    /// opening while you type. That goes for every answer until you're done with the word.
    list_wanted: Option<(u64, usize)>,
    /// How far the tabs are scrolled, and which tab, place and width of the window that was for.
    pub(crate) tab_strip: (gpui::ScrollHandle, std::cell::Cell<(u64, usize, usize, f32)>),
    /// Which way you're scrolling on a trackpad.
    pub(crate) gesture: gpui::OngoingScroll,
    /// How many columns the longest line has at most, for a tab and a version of its text.
    pub(crate) widest: Option<(u64, u64, usize)>,
    pub(crate) bounds: Bounds<Pixels>,
    /// Where the main cursor was last drawn.
    pub(crate) caret: Point<Pixels>,
    /// The same for the text box that has the keyboard.
    pub(crate) box_caret: Point<Pixels>,
    drag_from: Option<usize>,
    servers: HashMap<ServerKey, Server>,
    generation: u64,
    /// The latest version of any text that a server was sent. None is used twice, so that nothing
    /// about a file you closed is taken for what's in it when you open it again.
    sent: u64,
    pending: HashMap<(u64, u64), Pending>,
    /// The tabs that a formatter runs for, the versions of their text, and their paths, because the
    /// settings depend on those.
    formatting: Vec<(u64, u64, PathBuf)>,
    events: mpsc::UnboundedSender<(ServerKey, u64, Event)>,
    closing: bool,
    /// The question whether to close without saving is on screen.
    asking_to_close: bool,
    /// Where the session is kept. `None` if another running editor has it.
    session: Option<Arc<Mutex<Store>>>,
    /// Until the last session is back, it must not be written over.
    restoring: bool,
    snapshots: u64,
    /// Tabs of the last session whose files are still being read, and their places.
    arriving: Vec<(usize, SavedTab)>,
    /// Unsaved text can't be kept right now, for example because the disk is full.
    pub(crate) session_problem: bool,
    /// The tabs for which it's being checked if their file is still there.
    looking_for_files: Vec<u64>,
    /// Closed tabs, until it's known that their file is still there. The session keeps them.
    pub(crate) closed: Vec<(u64, SavedTab)>,
    pub(crate) window_bounds: Option<[f32; 4]>,
    pub(crate) window_screen: Option<String>,
    /// Goes up when the settings are applied, so that nothing older is applied later.
    pub(crate) config_version: u64,
    pub(crate) shared_files: SharedFiles,
    _keeps_notes: KeepsNotes,
    /// What's applied may not be the latest, so `watch_config` has to read it again.
    pub(crate) config_outdated: bool,
    /// A line that you went to before there was a file, and the value of `acts` then.
    pub(crate) line_wanted: Option<(u64, usize)>,
    /// The folder you chose to work in.
    pub(crate) folder: Option<PathBuf>,
    pub(crate) recent: Vec<PathBuf>,
    pub(crate) folders: Vec<PathBuf>,
}

/// What to do once a file has been read.
#[derive(Clone)]
pub(crate) enum Then {
    Show,
    /// To a place in the file, and then perhaps a little further.
    GoTo(Position, Option<Motion>),
    /// To a place that a language server gave, but not at all if you've done something since.
    Definition(Position),
}

/// What a save may replace.
enum Over {
    /// The version that the tab shows. If there's another one by now, it asks.
    Shown,
    /// This one, because you agreed to it.
    Agreed(Option<Stamp>),
}

impl Workspace {
    pub fn new(window: &mut Window, cx: &mut Context<Self>) -> Self {
        let (events, mut incoming) = mpsc::unbounded();
        cx.spawn_in(window, async move |this, cx| {
            while let Some((key, generation, event)) = incoming.next().await {
                if this.update_in(cx, |this, window, cx| this.server_event(key, generation, event, window, cx)).is_err() {
                    break;
                }
            }
        })
        .detach();

        cx.observe_window_display(window, |this, window, cx| this.window_screen = screen_of(window, cx)).detach();
        // Whatever is still running for you ends with the editor.
        cx.on_app_quit(|this, _| {
            this.end_tests();
            keep_notes();
            async {}
        })
        .detach();
        cx.observe_window_activation(window, |this, window, cx| {
            if window.is_window_active() {
                this.window_activated();
                this.look_for_gone_files(cx);
                // Another program may have changed files meanwhile.
                this.servers.values_mut().for_each(|server| server.outdated = true);
                cx.notify();
            }
        })
        .detach();

        // While a new shortcut is being recorded, key presses must not do what they normally do.
        let this = cx.weak_entity();
        cx.intercept_keystrokes(move |event, _, cx| {
            let recorded = this.update(cx, |this, cx| {
                let recording = this.is_recording_shortcut();
                if recording {
                    this.record_key(&event.keystroke, cx);
                }
                recording
            });
            if recorded.unwrap_or(false) {
                cx.stop_propagation();
            }
        })
        .detach();

        let this = cx.weak_entity();
        window.on_window_should_close(cx, move |window, cx| {
            this.update(cx, |this, cx| this.may_close(window, cx)).unwrap_or(true)
        });

        let mut workspace = Workspace {
            focus: cx.focus_handle(),
            tabs: vec![],
            active: 0,
            next_id: 0,
            edits: 0,
            acts: 0,
            message: String::new(),
            popup: None,
            hover: None,
            rename: None,
            find: Find {
                open: false,
                replacing: false,
                focus: None,
                boxes: [Document::new(""), Document::new("")],
                options: Search::default(),
                matches: Matches { ranges: vec![], capped: false },
                error: None,
                found: None,
                running: false,
                jump: None,
                origin: 0,
            },
            goto: None,
            tests: Tests::default(),
            shortcuts: None,
            problems_screen: None,
            settings: None,
            sync: SyncStatus::default(),
            front: None,
            changing_shortcut: false,
            marked: None,
            marked_at: vec![],
            list_wanted: None,
            tab_strip: Default::default(),
            gesture: Default::default(),
            widest: None,
            bounds: Bounds::default(),
            caret: Point::default(),
            box_caret: Point::default(),
            drag_from: None,
            servers: HashMap::new(),
            generation: 0,
            sent: 0,
            pending: HashMap::new(),
            formatting: vec![],
            events,
            closing: false,
            asking_to_close: false,
            session: None,
            restoring: false,
            snapshots: 0,
            arriving: vec![],
            session_problem: false,
            looking_for_files: vec![],
            closed: vec![],
            window_bounds: None,
            window_screen: screen_of(window, cx),
            config_version: 0,
            shared_files: SharedFiles::default(),
            _keeps_notes: KeepsNotes,
            config_outdated: false,
            line_wanted: None,
            folder: None,
            recent: vec![],
            folders: vec![],
        };
        workspace.add_tab(None, Document::new(""), None);
        workspace.start_sync();
        workspace.watch_config(cx);
        workspace
    }

    pub fn report_config_problems(&mut self, problems: Vec<String>) {
        if let Some(first) = problems.first() {
            let more = if problems.len() > 1 { format!(" (and {} more)", problems.len() - 1) } else { String::new() };
            self.message = format!("Settings problem: {first}{more}");
        }
    }

    // ---- For tests and the status bar ----

    pub fn text(&self) -> String {
        self.tab().text()
    }
    pub fn is_unprotected(&self) -> bool {
        self.session_problem
    }
    pub fn message(&self) -> String {
        // Until it's solved, whatever else there is to say.
        let stray = (self.front.is_none() && self.tab().stray_returns).then_some(STRAY_RETURNS);
        [Some(self.message.as_str()).filter(|message| !message.is_empty()), stray].into_iter().flatten().collect::<Vec<_>>().join(" · ")
    }
    pub fn problems(&self) -> Vec<String> {
        self.tab().problems.iter().map(|(_, message)| message.clone()).collect()
    }
    pub fn completions(&self) -> Vec<String> {
        self.popup.iter().flat_map(|p| (0..p.shown.len()).map(|row| p.item(row).item.label.clone())).collect()
    }
    pub fn hover_text(&self) -> Option<&str> {
        self.hover.as_deref()
    }
    pub fn tab_names(&self) -> Vec<String> {
        self.tabs.iter().map(Tab::name).collect()
    }
    /// The colour of the text at an offset, once it's known.
    pub fn style_at(&self, at: usize) -> Option<editor_syntax::Style> {
        let (tab, text) = (self.tab(), self.tab().document.snapshot());
        let colours = tab.colours.as_ref()?;
        // All of the character, which can be several bytes.
        let end = text.char_to_byte((text.byte_to_char(at.min(text.len_bytes())) + 1).min(text.len_chars()));
        let styles = colours.grammar.styles(colours.tree.as_ref()?, &text, at..end);
        styles.first().map(|(_, style)| *style)
    }
    pub fn match_count(&self) -> usize {
        self.find.matches.ranges.len()
    }
    pub fn is_settled(&self) -> bool {
        !self.find.running
    }
    pub fn selected(&self) -> Vec<String> {
        let document = &self.tab().document;
        document.selections().iter().map(|s| document.slice(s.range())).collect()
    }
    pub fn cursor(&self) -> Position {
        let document = &self.tab().document;
        document.position(document.selections()[0].head)
    }
    pub fn is_modified(&self) -> bool {
        self.tab().is_unsaved()
    }

    pub(crate) fn tab(&self) -> &Tab {
        &self.tabs[self.active]
    }
    pub(crate) fn tab_mut(&mut self) -> &mut Tab {
        &mut self.tabs[self.active]
    }
    fn index_of(&self, id: u64) -> Option<usize> {
        self.tabs.iter().position(|tab| tab.id == id)
    }

    // ---- Sessions ----

    /// Brings back the last session and opens `paths`. From then on, the session is kept up
    /// to date, so nothing is lost even if the editor crashes.
    pub fn restore(&mut self, folder: &Path, paths: Vec<PathBuf>, window: &mut Window, cx: &mut Context<Self>) {
        // Also if the session can't be kept, because then closing has to ask.
        cx.spawn(async move |this, cx| {
            loop {
                cx.background_executor().timer(Duration::from_millis(700)).await;
                if this.update(cx, |this, cx| this.look_for_gone_files(cx)).is_err() {
                    return;
                }
            }
        })
        .detach();
        let store = match Store::open(folder) {
            Ok(store) => Arc::new(Mutex::new(store)),
            Err(error) => {
                self.session_problem = true;
                self.message = format!("Unsaved text can't be kept safe: {error}");
                for path in paths {
                    self.open(path, window, cx);
                }
                return;
            }
        };
        self.session = Some(store.clone());
        self.restoring = true;
        let acts = self.acts;
        // Whatever ends the editor, this still runs.
        cx.on_app_quit(|this, _| {
            this.save_session();
            async {}
        })
        .detach();
        let reading = cx.background_spawn(async move { store.lock().unwrap().read() });
        cx.spawn_in(window, async move |this, cx| {
            let (session, problem) = reading.await;
            let started = this.update_in(cx, |this, window, cx| {
                let Session { tabs, active, folder, recent, folders, window: _, screen: _ } = session;
                let mut active_id = None;
                // An earlier version also kept the one that stands in for no files.
                let tabs = if tabs.len() == 1 && tabs[0].path.is_none() && tabs[0].unsaved.is_none() { vec![] } else { tabs };
                for (index, tab) in tabs.into_iter().enumerate() {
                    // Unsaved text first. It's on this computer, so that's quick.
                    let Some(text) = tab.unsaved.clone() else {
                        this.arriving.push((index, tab));
                        continue;
                    };
                    let id = this.add_restored(index, tab, Document::unsaved(text));
                    if index == active {
                        active_id = Some(id);
                    }
                }
                if this.acts == acts && let Some(index) = active_id.and_then(|id| this.index_of(id)) {
                    this.activate(index, cx);
                }
                // Without folders, you haven't chosen one yet.
                if this.folders.is_empty() && let Some(folder) = folder {
                    this.folder = Some(folder.clone());
                    this.forget_if_gone(folder, cx);
                }
                // What you've chosen or opened meanwhile comes first.
                for (now, before, most) in [(&mut this.recent, recent, 50), (&mut this.folders, folders, 20)] {
                    for path in before {
                        if now.len() < most && !now.contains(&path) { now.push(path); }
                    }
                }
                this.restoring = false;
                if let Some(problem) = problem {
                    this.message = problem;
                }
                let show = (active_id.is_none() && paths.is_empty()).then_some(active);
                for path in paths {
                    this.open_since(acts, path, Then::Show, window, cx);
                }
                this.keep_session(cx);
                cx.notify();
                (this.arriving.clone(), show)
            });
            // The rest comes from files, which can be on a slow drive.
            let Ok((files, show)) = started else { return };
            let mut files = VecDeque::from(files);
            while let Some((index, tab)) = files.pop_front() {
                let path = tab.path.clone();
                let read = cx.background_spawn(async move {
                    match path {
                        Some(path) => files::read(&path).map(|(text, disk)| (Document::new(&text), disk)),
                        None => Ok((Document::new(""), None)),
                    }
                });
                let read = read.await;
                let updated = this.update(cx, |this, cx| {
                    let open = tab.path.is_some() && this.tabs.iter().any(|other| other.path == tab.path);
                    // Another tab is being saved over it. If that fails, it still has to come back.
                    if !open && tab.path.as_ref().is_some_and(|path| this.has(path)) {
                        return Some((index, tab));
                    }
                    this.arriving.retain(|(other, _)| *other != index);
                    cx.notify();
                    // Opened by you in the meantime.
                    if open {
                        return None;
                    }
                    match read {
                        Ok((document, disk)) => {
                            let blank = this.nothing_open();
                            let id = this.add_restored(index, SavedTab { disk, ..tab }, document);
                            // Go there, unless you've started on something else.
                            if (blank || show == Some(index)) && this.acts == acts
                                && let Some(index) = this.index_of(id)
                            {
                                this.activate(index, cx);
                            }
                        }
                        // It had no unsaved changes, so nothing is lost.
                        Err(error) => this.message = format!("Couldn't reopen {}: {error}", tab.path.unwrap_or_default().display()),
                    }
                    None
                });
                match updated {
                    Ok(None) => {}
                    Ok(Some(later)) => {
                        files.push_back(later);
                        cx.background_executor().timer(Duration::from_millis(200)).await;
                    }
                    Err(_) => return,
                }
            }
        })
        .detach();
    }

    /// Stops working in a folder that isn't there any more. Its drive can take long to say so.
    fn forget_if_gone(&mut self, folder: PathBuf, cx: &mut Context<Self>) {
        let looking = cx.background_spawn(async move { (folder.is_dir(), folder) });
        cx.spawn(async move |this, cx| {
            let (there, folder) = looking.await;
            this.update(cx, |this, _| this.folder.take_if(|chosen| !there && *chosen == folder)).ok();
        })
        .detach();
    }

    /// Adds a tab from the last session in its old place, without going to it.
    fn add_restored(&mut self, order: usize, tab: SavedTab, mut document: Document) -> u64 {
        let selections = tab.selections.iter().map(|s| Selection { anchor: s.anchor.min(document.len()), head: s.head.min(document.len()) });
        let selections: Vec<Selection> = selections.collect();
        if !selections.is_empty() {
            document.set_selections(selections);
        }
        let before = self.tab().id;
        if self.nothing_open() {
            self.tabs.clear();
        }
        let (mut path, mut disk) = (tab.path, tab.disk);
        // Opened by you in the meantime. The unsaved text still needs a tab of its own.
        if path.is_some() && self.tabs.iter().any(|tab| tab.path == path) {
            self.message = in_separate_tab(&path.take().unwrap_or_default());
            disk = None;
        }
        let new = self.new_tab(path, document, disk);
        let index = self.insert_tab(new);
        let mut tab_ = self.tabs.remove(index);
        tab_.scroll = tab.scroll;
        tab_.order = Some(order);
        tab_.wanted = tab_.path.is_none();
        let id = tab_.id;
        let place = place_for(order, self.tabs.iter().map(|tab| tab.order));
        self.tabs.insert(place, tab_);
        self.active = self.index_of(before).or(self.index_of(id)).unwrap_or(0);
        if self.tab().id != before {
            // What you've typed in the box is about this file now.
            self.opened_behind();
        }
        id
    }

    /// Whether no files are open. The one empty tab isn't drawn then, but typing goes into it.
    pub(crate) fn nothing_open(&self) -> bool {
        self.tabs.len() == 1 && self.tabs[0].path.is_none() && self.tabs[0].document.is_empty() && !self.tabs[0].document.is_modified() && !self.tabs[0].wanted
    }

    /// Whether a tab has this file, or is about to have it.
    fn has(&self, path: &Path) -> bool {
        self.tabs.iter().any(|tab| tab.path.as_deref() == Some(path) || tab.saving.as_deref() == Some(path))
    }

    /// Whether files from the last session may still appear.
    pub(crate) fn is_starting(&self) -> bool {
        (self.session.is_none() && !self.session_problem) || self.restoring || !self.arriving.is_empty()
    }

    fn new_file(&mut self) {
        self.find.focus = None;
        if self.nothing_open() {
            self.front = None;
            self.close_popups();
        } else {
            self.add_tab(None, Document::new(""), None);
        }
        self.tab_mut().wanted = true;
    }

    fn current_session(&mut self) -> (Session, Vec<(u64, u64)>, u64) {
        self.snapshots += 1;
        // A tab that's being saved counts as unsaved until that has worked.
        let nothing_open = self.nothing_open();
        let mut tabs: Vec<(Option<usize>, SavedTab, (u64, u64))> = self
            .tabs
            .iter()
            // The empty tab that stands in for no files isn't one of yours.
            .filter(|_| !nothing_open)
            .map(|tab| {
                let saved = SavedTab {
                    path: tab.path.clone(),
                    disk: tab.disk,
                    unsaved: (tab.is_unsaved() || tab.saving.is_some()).then(|| tab.document.snapshot()),
                    selections: tab.document.selections().iter().take(1000).copied().collect(),
                    scroll: tab.scroll,
                };
                (tab.order, saved, (tab.id, tab.document.version()))
            })
            .collect();
        // Those that are still on their way belong to the session too.
        let mut active = self.active;
        for (order, tab) in &self.arriving {
            let place = place_for(*order, tabs.iter().map(|(order, ..)| *order));
            active += (place <= active) as usize;
            tabs.insert(place, (Some(*order), tab.clone(), (u64::MAX, *order as u64)));
        }
        if nothing_open {
            active = 0;
        }
        tabs.extend(self.closed.iter().map(|(id, tab)| (None, tab.clone(), (*id, u64::MAX))));
        let (tabs, versions) = tabs.into_iter().map(|(_, tab, version)| (tab, version)).unzip();
        let session = Session {
            tabs,
            active,
            folder: self.folder.clone(),
            recent: self.recent.clone(),
            folders: self.folders.clone(),
            window: self.window_bounds,
            screen: self.window_screen.clone(),
        };
        (session, versions, self.snapshots)
    }

    /// Writes the session within a second of any change, for as long as the window is open.
    fn keep_session(&mut self, cx: &mut Context<Self>) {
        cx.spawn(async move |this, cx| {
            let mut last = None;
            loop {
                cx.background_executor().timer(Duration::from_millis(700)).await;
                // Asked for each time, so that a closed window lets go of the session at once.
                let Ok((Some(store), (session, versions, number))) = this.update(cx, |this, _| (this.session.clone(), this.current_session())) else { break };
                // Comparing the text itself would be slow, and its version says the same.
                let mut outline = session.clone();
                let unsaved: Vec<bool> = outline.tabs.iter_mut().map(|tab| tab.unsaved.take().is_some()).collect();
                let now = Some((outline, unsaved, versions.clone()));
                if now == last {
                    continue;
                }
                let result = cx.background_spawn(async move { store.lock().unwrap().write(&session, &versions, number) }).await;
                let failed = result.is_err();
                if !failed {
                    last = now;
                }
                let updated = this.update(cx, |this, cx| {
                    if this.session_problem != failed {
                        this.session_problem = failed;
                        this.message = match result {
                            Ok(()) => "Unsaved text is kept safe again".into(),
                            Err(error) => format!("Unsaved text can't be kept safe right now: {error}"),
                        };
                        cx.notify();
                    }
                });
                if updated.is_err() {
                    break;
                }
            }
        })
        .detach();
    }

    /// Writes the session right now. Returns whether everything unsaved is safe.
    pub fn save_session(&mut self) -> bool {
        let Some(store) = self.session.clone().filter(|_| !self.restoring) else { return false };
        let (session, versions, number) = self.current_session();
        let result = store.lock().unwrap().write(&session, &versions, number);
        match result {
            Ok(()) => true,
            Err(error) => {
                self.message = format!("Your session couldn't be saved: {error}");
                false
            }
        }
    }

    // ---- Tabs and files ----

    /// Adds a tab and goes to it.
    pub(crate) fn add_tab(&mut self, path: Option<PathBuf>, document: Document, disk: Option<Stamp>) {
        let tab = self.new_tab(path, document, disk);
        self.active = self.insert_tab(tab);
        self.front = None;
        self.close_popups();
    }

    fn new_tab(&mut self, path: Option<PathBuf>, document: Document, disk: Option<Stamp>) -> Tab {
        self.next_id += 1;
        Tab {
            id: self.next_id,
            colours: colours(path.as_deref(), &document),
            path,
            document,
            scroll: (0., 0.),
            reveal: false,
            problems: vec![],
            server: None,
            sent: 0,
            stray_returns: false,
            disk,
            read: disk,
            order: None,
            gone: false,
            saving: None,
            save_began: None,
            close_when_saved: false,
            wanted: false,
            save_again: None,
        }
    }

    /// Adds a tab without getting in the way of what you're doing. Returns its place.
    fn insert_tab(&mut self, tab: Tab) -> usize {
        // A file replaces the empty tab the window started with.
        if self.nothing_open() && tab.path.is_some() {
            self.tabs[0] = tab;
        } else {
            self.tabs.push(tab);
        }
        let index = self.tabs.len() - 1;
        self.connect(index);
        index
    }

    pub(crate) fn activate(&mut self, index: usize, cx: &mut Context<Self>) {
        self.active = index;
        self.front = None;
        // The button can still be down after Command-click, and that drag was in the other place.
        self.drag_from = None;
        if let Some(path) = self.tab().path.clone() {
            self.used(path);
        }
        self.close_popups();
        cx.notify();
    }

    /// Updates a file with no unsaved changes to what's now on disk.
    pub(crate) fn show_new_contents(&mut self, index: usize, text: &str, disk: Stamp) {
        let edits = smallest_edit(&self.tabs[index].text(), text).into_iter().collect();
        self.show_edits(index, edits, disk);
    }

    /// Shows changes that are in the file already.
    pub(crate) fn show_edits(&mut self, index: usize, edits: Vec<Edit>, disk: Stamp) {
        let tab = &mut self.tabs[index];
        (tab.disk, tab.read) = (Some(disk), Some(disk));
        tab.document.edit(edits);
        let state = tab.document.begin_save();
        tab.document.mark_saved(state);
        self.end_completion();
        self.changed(index);
    }

    fn end_completion(&mut self) {
        self.popup = None;
        self.list_wanted = None;
        // Nor may an answer that's still on its way open it again.
        self.pending.retain(|_, pending| !matches!(pending.ask, Ask::Completion));
    }

    pub(crate) fn close_popups(&mut self) {
        self.end_completion();
        self.hover = None;
        self.rename = None;
        self.goto = None;
        self.marked = None;
    }

    /// The line at the top of the window, for tests.
    pub fn first_line(&self) -> usize {
        (self.tab().scroll.1 / look().line_height as f64).round() as usize
    }

    pub fn open(&mut self, path: PathBuf, window: &mut Window, cx: &mut Context<Self>) {
        self.open_then(path, Then::Show, window, cx);
    }

    pub(crate) fn open_then(&mut self, path: PathBuf, then: Then, window: &mut Window, cx: &mut Context<Self>) {
        self.open_since(self.acts, path, then, window, cx);
    }

    /// `acts` is from when you asked for it. If you've done something since, it only gets a tab.
    fn open_since(&mut self, acts: u64, path: PathBuf, then: Then, window: &mut Window, cx: &mut Context<Self>) {
        let open = |this: &Self, path: &Path| this.tabs.iter().position(|tab| tab.path.as_deref() == Some(path));
        let mut there = None;
        if self.acts == acts && let Some(index) = open(self, &path) {
            // At once, so that what you type next goes there.
            self.opened(index, then.clone(), cx);
            // A language server means what's in the tab. Any other path can be a link by now, and
            // the tab still has the file that was there before.
            if matches!(then, Then::Definition(_)) {
                return;
            }
            there = Some(path.clone());
        }
        let edits = self.edits;
        let known: Vec<PathBuf> = self.tabs.iter().filter_map(|tab| tab.path.clone()).collect();
        let reading = cx.background_spawn(async move {
            // One path per file, so a file can't be open twice under different names.
            let path = std::fs::canonicalize(&path).or_else(|_| std::path::absolute(&path)).unwrap_or(path);
            let read = if known.contains(&path) {
                // Going to its tab doesn't have to wait until a big file is read again.
                Err(std::io::Error::other("it was closed just now"))
            } else if path.exists() {
                files::read(&path)
            } else {
                Ok((String::new(), None))
            };
            (path, read.map(|(text, disk)| (Document::new(&text), disk)))
        });
        cx.spawn_in(window, async move |this, cx| {
            let (path, result) = reading.await;
            if there.as_ref() == Some(&path) {
                return;
            }
            this.update(cx, |this, cx| {
                // Also if the file that you asked in has closed since, which a save can hold up.
                if matches!(then, Then::Definition(_)) && (this.acts, this.edits) != (acts, edits) {
                    return;
                }
                cx.notify();
                // It can be open already under this path, or since this was reading.
                let (index, new) = match (open(this, &path), result) {
                    (Some(index), _) => (index, false),
                    (None, Err(error)) => return this.message = format!("Couldn't open {}: {error}", path.display()),
                    (None, Ok(_)) if this.has(&path) => {
                        return this.message = format!("{} is being saved from another tab. Try again in a moment.", path.display());
                    }
                    (None, Ok((document, disk))) => {
                        let tab = this.new_tab(Some(path.clone()), document, disk);
                        (this.insert_tab(tab), true)
                    }
                };
                // You're doing something else by now, so it only gets a tab.
                if this.acts != acts {
                    if let Then::GoTo(position, motion) = then && new {
                        this.put_cursor(index, position, motion);
                    }
                    this.opened_behind();
                    this.used(path);
                    return this.message = format!("Opened {}", this.tabs[index].name());
                }
                this.opened(index, then, cx);
            })
            .ok();
        })
        .detach();
    }

    pub(crate) fn put_cursor(&mut self, index: usize, position: Position, motion: Option<Motion>) {
        let tab = &mut self.tabs[index];
        let at = tab.document.offset(position);
        tab.document.set_selections(vec![Selection::cursor(at)]);
        if let Some(motion) = motion {
            tab.document.move_all(motion, false);
        }
        tab.reveal = true;
    }

    fn opened(&mut self, index: usize, then: Then, cx: &mut Context<Self>) {
        // You've gone somewhere, so that's where you type next. The find box can stay open.
        self.find.focus = None;
        match then {
            Then::Show => self.activate(index, cx),
            Then::GoTo(position, motion) => {
                self.activate(index, cx);
                self.put_cursor(index, position, motion);
            }
            Then::Definition(position) => {
                self.activate(index, cx);
                if !self.tab().stray_returns {
                    self.put_cursor(index, position, None);
                }
            }
        }
        cx.notify();
    }

    pub(crate) fn save(&mut self, index: usize, window: &mut Window, cx: &mut Context<Self>) {
        self.save_from(index, SystemTime::now(), window, cx);
    }

    /// `asked` is when you asked for it. Everything from here on can take a while.
    fn save_from(&mut self, index: usize, asked: SystemTime, window: &mut Window, cx: &mut Context<Self>) {
        let tab = &mut self.tabs[index];
        // First, because it can be the one that gives it a name.
        if tab.saving.is_some() {
            tab.save_again = Some((asked, tab.document.version()));
            return;
        }
        let Some(path) = tab.path.clone() else {
            return self.save_as(index, false, window, cx);
        };
        self.write(index, path, Over::Shown, asked, window, cx);
    }

    /// Leaves a tab as it is, unsaved, and drops what was waiting for its save.
    fn give_up_save(&mut self, index: usize) {
        let tab = &mut self.tabs[index];
        (tab.saving, tab.save_again, tab.close_when_saved) = (None, None, false);
        tab.document.cancel_save();
        self.tests.after_saving = None;
    }

    /// With `close`, the tab closes once that has worked.
    fn save_as(&mut self, index: usize, close: bool, window: &mut Window, cx: &mut Context<Self>) {
        let tab = &self.tabs[index];
        let id = tab.id;
        let home = || PathBuf::from(std::env::var_os("HOME").unwrap_or_default());
        let folder = tab.path.as_ref().and_then(|path| path.parent()).map_or_else(home, Path::to_path_buf);
        // The system dialog itself asks before replacing an existing file.
        let choice = cx.prompt_for_new_path(&folder, Some(&tab.name()));
        cx.spawn_in(window, async move |this, cx| {
            if let Ok(Ok(Some(path))) = choice.await {
                let asked = SystemTime::now();
                this.update_in(cx, |this, window, cx| {
                    if let Some(index) = this.index_of(id) {
                        // Right away, so that nothing newer than what the dialog asked about is replaced.
                        let found = files::stamp(&path);
                        this.write(index, path, Over::Agreed(found), asked, window, cx);
                        this.tabs[index].close_when_saved |= close;
                    }
                })
                .ok();
            }
        })
        .detach();
    }

    fn write(&mut self, index: usize, path: PathBuf, over: Over, asked: SystemTime, window: &mut Window, cx: &mut Context<Self>) {
        let tab = &mut self.tabs[index];
        if tab.saving.is_some() {
            // Two writes at once could finish in the wrong order and leave the older text.
            self.message = "Still saving. Try again in a moment.".into();
            return cx.notify();
        }
        // From here on, closing and other saves wait for this one.
        (tab.saving, tab.save_began) = (Some(path.clone()), Some(cx.background_executor().now()));
        let (id, state, text) = (tab.id, tab.document.begin_save(), tab.document.snapshot());
        // In the background, because a drive can take long to answer.
        let looking = cx.background_spawn(async move {
            // The file itself may not exist yet, but its folder does. This also sees through links.
            let path = std::fs::canonicalize(&path).unwrap_or_else(|_| {
                let folder = path.parent().and_then(|folder| std::fs::canonicalize(folder).ok());
                folder.zip(path.file_name()).map_or(path.clone(), |(folder, name)| folder.join(name))
            });
            (files::stamp(&path), path)
        });
        cx.spawn_in(window, async move |this, cx| {
            let (found, path) = looking.await;
            let checked = this.update_in(cx, |this, window, cx| {
                let index = this.index_of(id)?;
                let taken = |tab: &Tab| tab.path.as_ref() == Some(&path) || tab.saving.as_ref() == Some(&path);
                if this.tabs.iter().enumerate().any(|(other, tab)| other != index && taken(tab)) {
                    this.give_up_save(index);
                    this.message = format!("{} is open in another tab. Close it first.", path.display());
                    cx.notify();
                    return None;
                }
                let tab = &mut this.tabs[index];
                tab.saving = Some(path.clone());
                let question = match over {
                    Over::Agreed(agreed) => return Some((agreed, None)),
                    // If it was deleted, there's nothing to replace.
                    Over::Shown => (found != tab.disk && !(tab.gone && found.is_none() && !tab.document.is_modified())).then(|| window.prompt(
                        PromptLevel::Warning,
                        &format!("{} was changed by another program", tab.name()),
                        Some("Saving will replace those changes with yours."),
                        &["Replace", "Cancel"],
                        cx,
                    )),
                };
                Some((found, question))
            });
            let Ok(Some((replaces, question))) = checked else { return };
            // The save goes on after the question, with the text from when you asked for it.
            let mut asked = asked;
            if let Some(question) = question {
                if question.await != Ok(0) {
                    this.update(cx, |this, _| if let Some(index) = this.index_of(id) { this.give_up_save(index) }).ok();
                    return;
                }
                asked = SystemTime::now();
            }
            let started = this.update(cx, |this, cx| {
                this.index_of(id)?;
                // Of the synced settings, each save counts, also if the next one takes it back.
                let shared = this.shared_files.get(&path).filter(|_| this.is_synced());
                let writing = cx.background_spawn({
                    let path = path.clone();
                    let shared = shared.clone();
                    async move {
                        let notes = shared.map(|shared| note_save(&shared, asked, &files::read_config(&path).unwrap_or_default(), &text.to_string()));
                        let saved = files::write(&path, replaces, text.chunks())?;
                        notes.into_iter().flatten().for_each(editor_sync::Change::made);
                        Ok::<_, std::io::Error>(saved)
                    }
                });
                Some((writing, shared))
            });
            let Ok(Some((writing, shared))) = started else { return };
            let result = writing.await;
            if shared.is_some() {
                // Can wait for a sync, so nothing waits for it.
                cx.background_spawn(async { notice() }).detach();
            }
            this.update_in(cx, |this, window, cx| {
                let Some(index) = this.index_of(id) else { return };
                this.tabs[index].saving = None;
                let close = std::mem::take(&mut this.tabs[index].close_when_saved) && result.is_ok();
                match result {
                    Ok(disk) => {
                        this.servers.values_mut().for_each(|server| server.outdated = true);
                        // Unsaved text can have come back for this file since. It's another one now.
                        let other = this.tabs.iter().position(|tab| tab.id != id && tab.path.as_ref() == Some(&path));
                        if let Some(other) = other {
                            this.disconnect(other);
                            let other = &mut this.tabs[other];
                            (other.path, other.disk, other.read, other.colours) = (None, None, None, None);
                        }
                        let message = if other.is_some() { in_separate_tab(&path) } else { format!("Saved {}", path.file_name().unwrap_or_default().display()) };
                        let tab = &mut this.tabs[index];
                        (tab.disk, tab.gone) = (Some(disk), false);
                        // If you kept typing during the save, those edits are still unsaved.
                        tab.document.mark_saved(state);
                        let moved = tab.path.as_ref() != Some(&path);
                        if moved {
                            // Answers still on their way are about the old file.
                            this.edits += 1;
                            this.disconnect(index);
                            this.tabs[index].colours = colours(Some(&path), &this.tabs[index].document);
                            this.tabs[index].path = Some(path);
                        }
                        // First, because what connecting says is more important.
                        this.message = message;
                        if moved { this.connect(index) } else { this.report_saved(index) }
                        this.tell_servers(index);
                        if let Some((asked, version)) = this.tabs[index].save_again.take().filter(|_| this.tabs[index].document.is_modified()) {
                            // What you've typed since is saved too.
                            let asked = if this.tabs[index].document.version() == version { asked } else { SystemTime::now() };
                            this.save_from(index, asked, window, cx);
                        }
                    }
                    Err(error) => {
                        this.tabs[index].save_again = None;
                        this.tests.after_saving = None;
                        this.message = format!("Couldn't save: {error}");
                    }
                }
                if close {
                    this.close_tab(index, window, cx);
                }
                this.run_if_saved(cx);
                cx.notify();
            })
            .ok();
        })
        .detach();
    }

    fn close_tab(&mut self, index: usize, window: &mut Window, cx: &mut Context<Self>) {
        let tab = &mut self.tabs[index];
        if tab.saving.is_some() {
            // Until it finishes, there's no telling whether the file matches the screen.
            tab.close_when_saved = true;
            return;
        }
        if !tab.is_unsaved() {
            let id = tab.id;
            if let Some(path) = tab.path.clone().filter(|_| tab.disk.is_some()) {
                let copy = SavedTab { path: Some(path.clone()), disk: None, unsaved: Some(tab.document.snapshot()), selections: vec![], scroll: (0., 0.) };
                self.closed.push((id, copy));
                self.bring_back_if_gone(id, path, cx);
            }
            return self.remove_tab(id, cx);
        }
        let id = tab.id;
        let (question, why) = if tab.gone {
            (format!("Save {}?", tab.name()), "Another program has deleted this file, so all of its text will be lost if you don't save it.")
        } else {
            (format!("Save changes to {}?", tab.name()), "Your changes will be lost if you don't save them.")
        };
        let answer = window.prompt(
            PromptLevel::Warning,
            &question,
            Some(why),
            &["Save", "Don't Save", "Cancel"],
            cx,
        );
        cx.spawn_in(window, async move |this, cx| {
            let answer = answer.await;
            this.update_in(cx, |this, window, cx| match (answer, this.index_of(id)) {
                // The tab only closes once it's saved, so not if that fails or you cancel it.
                (Ok(0), Some(index)) if this.tabs[index].path.is_none() => this.save_as(index, true, window, cx),
                (Ok(0), Some(index)) => {
                    this.save(index, window, cx);
                    this.tabs[index].close_when_saved = true;
                }
                (Ok(1), Some(_)) => this.remove_tab(id, cx),
                _ => {}
            })
            .ok();
        })
        .detach();
    }

    /// If another program has deleted the file, the tab had the only copy of its text.
    fn bring_back_if_gone(&mut self, id: u64, path: PathBuf, cx: &mut Context<Self>) {
        // In the background, because a drive can take long to answer.
        let looking = cx.background_spawn(async move { (is_gone(&path), path) });
        cx.spawn(async move |this, cx| {
            let (gone, path) = looking.await;
            this.update(cx, |this, cx| {
                let copy = this.closed.iter().position(|(closed, _)| *closed == id).and_then(|index| this.closed.remove(index).1.unsaved);
                let Some(copy) = copy.filter(|_| gone) else { return };
                let taken = this.tabs.iter().any(|tab| tab.path.as_ref() == Some(&path) || tab.saving.as_ref() == Some(&path));
                this.message = format!("{} was deleted by another program, so it's still open here. Save it to keep it.", path.file_name().unwrap_or_default().display());
                // You can have opened it again, which gave you an empty one. And you may be typing
                // somewhere else by now, so nothing else changes.
                let tab = this.new_tab(Some(path).filter(|_| !taken), Document::unsaved(copy), None);
                this.insert_tab(tab);
                this.opened_behind();
                cx.notify();
            })
            .ok();
        })
        .detach();
    }

    /// What's open is the only copy if another program has deleted the file, so it's unsaved then,
    /// and the session keeps it.
    fn look_for_gone_files(&mut self, cx: &mut Context<Self>) {
        // With changes too, because you can undo them.
        let known = |tab: &&Tab| tab.saving.is_none() && tab.disk.is_some();
        let mut files: Vec<(u64, PathBuf)> = self.tabs.iter().filter(known).filter_map(|tab| Some((tab.id, tab.path.clone()?))).collect();
        // One look at a time for each, and by itself, because its drive can take long to answer.
        files.retain(|(id, _)| !self.looking_for_files.contains(id));
        for (id, path) in files {
            self.looking_for_files.push(id);
            let looking = cx.background_spawn(async move {
                // Some programs save by deleting a file and making a new one.
                let gone = is_gone(&path) && {
                    std::thread::sleep(Duration::from_millis(100));
                    is_gone(&path)
                };
                (gone, path)
            });
            cx.spawn(async move |this, cx| {
                let (gone, path) = looking.await;
                this.update(cx, |this, cx| {
                    this.looking_for_files.retain(|other| *other != id);
                    let tab = this.tabs.iter_mut().find(|tab| tab.id == id && tab.path.as_ref() == Some(&path) && known(&&**tab));
                    // It can also be back.
                    if let Some(tab) = tab.filter(|tab| tab.gone != gone) {
                        tab.gone = gone;
                        cx.notify();
                    }
                })
                .ok();
            })
            .detach();
        }
    }

    fn remove_tab(&mut self, id: u64, cx: &mut Context<Self>) {
        let Some(index) = self.index_of(id) else { return };
        // Answers still on their way may describe text that only this tab had.
        self.edits += 1;
        self.disconnect(index);
        self.tabs.remove(index);
        if self.tabs.is_empty() {
            self.add_tab(None, Document::new(""), None);
        }
        if self.active > index || self.active >= self.tabs.len() {
            self.active -= 1;
        }
        self.close_popups();
        cx.notify();
    }

    /// Whether the window can close now. If not, asks what to do with unsaved files.
    pub(crate) fn may_close(&mut self, window: &mut Window, cx: &mut Context<Self>) -> bool {
        // A save gets a moment to finish, but the drive may never answer.
        let now = cx.background_executor().now();
        let just_began = |tab: &Tab| tab.save_began.is_some_and(|began| now.duration_since(began) < Duration::from_secs(2));
        if !self.closing && self.tabs.iter().any(|tab| tab.saving.is_some() && just_began(tab)) {
            self.message = "Still saving. Try again in a moment.".into();
            cx.notify();
            return false;
        }
        self.may_end(window, cx)
    }

    /// The same, but doesn't give a save any time.
    pub(crate) fn may_end(&mut self, window: &mut Window, cx: &mut Context<Self>) -> bool {
        // During a save, it isn't known yet which text the file will have.
        let unsaved = self.tabs.iter().filter(|tab| tab.is_unsaved() || tab.saving.is_some()).map(Tab::name);
        // It isn't known yet whether these are only here.
        let closed = self.closed.iter().filter_map(|(_, tab)| Some(tab.path.as_ref()?.file_name()?.to_string_lossy().into_owned()));
        let unsaved: Vec<String> = unsaved.chain(closed).collect();
        // Unsaved text comes back next time, so there's nothing to ask.
        if self.closing || self.save_session() || unsaved.is_empty() {
            return true;
        }
        // The Dock can ask again meanwhile.
        if std::mem::replace(&mut self.asking_to_close, true) {
            return false;
        }
        // It can be minimised or behind another program.
        window.activate_window();
        cx.activate(true);
        let answer = window.prompt(
            PromptLevel::Warning,
            "Close without saving?",
            Some(&format!("Unsaved changes: {}", unsaved.join(", "))),
            &["Go Back", "Discard Changes"],
            cx,
        );
        cx.spawn_in(window, async move |this, cx| {
            let answer = answer.await;
            this.update_in(cx, |this, window, _| {
                this.asking_to_close = false;
                if answer == Ok(1) {
                    this.closing = true;
                    window.remove_window();
                }
            })
            .ok();
        })
        .detach();
        false
    }

    // ---- Commands ----

    pub fn run(&mut self, Run(command): &Run, window: &mut Window, cx: &mut Context<Self>) {
        use Command::*;
        self.acts += 1;
        self.message.clear();
        // Doing anything else means you no longer want to be taken to a match.
        self.find.jump = None;
        if *command == Cancel {
            // Also the hover that's still on its way, whatever else this closes.
            self.pending.retain(|_, pending| !matches!(pending.ask, Ask::Hover));
        }
        cx.notify();
        let used = match self.front {
            Some(Page::Shortcuts) => self.run_in_shortcuts(*command, cx),
            Some(Page::Settings) => self.run_in_settings(*command, cx),
            Some(Page::Problems) => self.run_in_problems(*command, window, cx),
            None => false,
        };
        if used || (self.goto.is_some() && self.run_in_goto(*command, window, cx)) {
            return;
        }
        if self.rename.is_some() && self.run_in_rename(*command, cx) {
            return;
        }
        if self.find.focus.is_some() && self.run_in_find(*command, window, cx) {
            return;
        }
        if let Some(popup) = &mut self.popup {
            let count = popup.shown.len();
            match command {
                Up | Down => {
                    popup.moved = true;
                    popup.selected = (popup.selected + if *command == Up { count - 1 } else { 1 }) % count;
                    return;
                }
                // Otherwise it starts a new line, as if the list weren't there.
                Newline if self.is_choosing() => return self.accept_completion(),
                Indent => return self.accept_completion(),
                Cancel => return self.end_completion(),
                _ => {}
            }
        }
        let had_hover = self.hover.take().is_some();
        // Deleting narrows or widens the list. Anything else closes it.
        let keep_popup = *command == DeleteLeft && self.popup.is_some();
        if *command != DeleteLeft {
            self.end_completion();
        }
        self.marked = None;
        let page = ((f32::from(self.bounds.size.height) / look().line_height) as isize - 2).max(1);
        let (language, unit) = self.indentation();
        let document = &mut self.tabs[self.active].document;
        match command {
            New => return self.new_file(),
            Open => return self.choose_file(window, cx),
            OpenFolder => return self.choose_folder(cx),
            Goto => return self.open_goto("", cx),
            GotoSymbol => return self.open_goto("@", cx),
            GotoLine => return self.open_goto(":", cx),
            GotoCommand => return self.open_goto(">", cx),
            GotoFolder => return self.open_recent_folders(cx),
            ZoomIn => return self.zoom(Some(1.), cx),
            ZoomOut => return self.zoom(Some(-1.), cx),
            ZoomReset => return self.zoom(None, cx),
            MoveLineUp => document.move_lines(false),
            MoveLineDown => document.move_lines(true),
            Save => return self.save(self.active, window, cx),
            SaveAs => return self.save_as(self.active, false, window, cx),
            CloseTab => return self.close_tab(self.active, window, cx),
            NextTab => return self.activate((self.active + 1) % self.tabs.len(), cx),
            PreviousTab => return self.activate((self.active + self.tabs.len() - 1) % self.tabs.len(), cx),
            Quit => {
                if self.may_close(window, cx) {
                    window.remove_window();
                }
                return;
            }
            Keybindings => return self.open_shortcuts(),
            Settings => return self.open_settings(cx),
            Problems => return self.open_problems(),
            SettingsFile => return self.open_settings_file(window, cx),
            SyncNow => return self.sync_now(cx),
            KeybindingsFile => {
                match keymap::create_user_file() {
                    Ok(path) => self.open(path, window, cx),
                    Err(error) => self.message = format!("Couldn't create the keybindings file: {error}"),
                }
                return;
            }

            Newline => document.newline_as(language, &unit),
            DeleteLeft => document.backspace(&unit),
            Indent => indent(document),
            Outdent => outdent(document),
            SelectNext => document.select_next(),
            CursorAbove => document.add_cursor(false),
            CursorBelow => document.add_cursor(true),
            Cancel if had_hover => {}
            Cancel if self.find.open => {
                self.close_find();
                return;
            }
            Cancel if self.tests.open && document.selections().len() == 1 => {
                self.tests.open = false;
                return;
            }
            Cancel => document.single_cursor(),

            Complete if document.selections().len() > 1 => self.message = "Completing works with one cursor only".into(),
            Complete => {
                self.list_wanted = Some((self.tab().id, self.typed_word().start));
                self.ask(Ask::Completion);
                // Typing asks for a list too, and doesn't say anything then.
                if self.client(self.active).is_none() {
                    self.message = self.tab().why_no_server();
                }
            }
            Hover => self.ask(Ask::Hover),
            Definition => self.ask(Ask::Definition),
            Format => return self.format(window, cx),
            Find | FindReplace | FindSelection => return self.open_find(*command),
            FindNext => return self.jump(Jump::Next),
            FindPrevious => return self.jump(Jump::Previous),
            FindAll => return self.jump(Jump::All),
            ReplaceOne => return self.replace(false, window, cx),
            ReplaceAll => return self.replace(true, window, cx),
            ToggleCase | ToggleWord | ToggleRegex => return self.toggle(*command),
            RunTests => return self.run_tests(window, cx),
            StopTests => return self.stop_tests(),
            NextFailure => return self.next_failure(window, cx),
            ToggleTests => return self.tests.open ^= true,
            Rename => {
                let at = document.selections()[0].head;
                let word = document.slice(name_at(document, at));
                let start = (document.position(at), document.version());
                if self.client(self.active).is_none() {
                    self.message = self.tab().why_no_server();
                } else if word.is_empty() {
                    self.message = "Put the cursor on a name first".into();
                } else {
                    let mut name = Document::new(&word);
                    name.select_all();
                    self.rename = Some((name, start));
                }
            }
            NextProblem => self.next_problem(),
            RestartServer => {
                if let Some(key) = self.tab().server.clone() {
                    self.servers.remove(&key);
                    let its: Vec<usize> = (0..self.tabs.len()).filter(|index| self.tabs[*index].server.as_ref() == Some(&key)).collect();
                    // All of them first, because the first one to connect brings the others along.
                    for index in &its {
                        self.tabs[*index].server = None;
                        self.tabs[*index].clear_problems();
                    }
                    its.into_iter().for_each(|index| self.connect(index));
                }
            }
            command => {
                edit_text(document, *command, page, false, cx);
            }
        }
        // Selecting everything shouldn't jump to the end of the file.
        self.tab_mut().reveal |= *command != SelectAll && *command != Copy;
        self.changed(self.active);
        if *command == DeleteLeft && self.typed_word().is_empty() {
            // Whatever comes next here is another word.
            self.list_wanted = None;
        }
        if keep_popup {
            self.filter_popup();
            if let Some(popup) = &mut self.popup {
                popup.older = true;
                self.ask(Ask::Completion);
            }
        }
    }

    fn choose_file(&mut self, window: &mut Window, cx: &mut Context<Self>) {
        let options = PathPromptOptions { files: true, directories: false, multiple: true, prompt: None };
        let choice = cx.prompt_for_paths(options);
        cx.spawn_in(window, async move |this, cx| {
            if let Ok(Ok(Some(paths))) = choice.await {
                this.update_in(cx, |this, window, cx| {
                    for path in paths {
                        this.open(path, window, cx);
                    }
                })
                .ok();
            }
        })
        .detach();
    }

    /// Keys while the rename box is open. Returns whether the key was used.
    fn run_in_rename(&mut self, command: Command, cx: &mut Context<Self>) -> bool {
        let Some((name, start)) = &mut self.rename else { return false };
        match command {
            Command::Cancel => self.rename = None,
            Command::Newline => {
                let (name, (position, version)) = (name.slice(0..name.len()).trim().to_string(), *start);
                self.rename = None;
                let document = &self.tab().document;
                if document.version() != version {
                    // Such as by formatting that was still running. Another name could be there now.
                    self.message = "Cancelled, because the file changed meanwhile".into();
                } else if !name.is_empty() {
                    let old = document.slice(name_at(document, document.offset(position)));
                    self.ask_with(Ask::Rename(old, SystemTime::now()), |client, path, _| client.rename(path, position, &name));
                }
            }
            command => {
                self.marked = None;
                if !edit_text(name, command, 1, true, cx) {
                    self.rename = None;
                    return false;
                }
            }
        }
        true
    }

    // ---- Find and replace ----

    /// Keys while a find box has the keyboard. Returns whether the key was used.
    fn run_in_find(&mut self, command: Command, window: &mut Window, cx: &mut Context<Self>) -> bool {
        let Some(focus) = self.find.focus else { return false };
        match command {
            Command::Cancel => self.close_find(),
            Command::Newline if focus == 0 => self.jump(Jump::Next),
            Command::Newline => self.replace(false, window, cx),
            Command::Indent | Command::Outdent => {
                self.marked = None;
                self.find.focus = Some(if self.find.replacing { 1 - focus } else { 0 });
            }
            command => {
                if !edit_text(&mut self.find.boxes[focus], command, 1, true, cx) {
                    return false;
                }
                self.marked = None;
                self.query_changed();
            }
        }
        true
    }

    fn open_find(&mut self, command: Command) {
        self.close_popups();
        let document = &self.tab().document;
        let selection = document.selections()[0].range();
        let word = document.word_at(selection.start);
        let chosen = if !selection.is_empty() { selection.clone() } else if command == Command::FindSelection { word } else { 0..0 };
        // Several lines are more likely to be something to search in than to search for.
        let one_line = document.line_of(chosen.start) == document.line_of(chosen.end) && chosen.len() < 1000;
        if one_line && !chosen.is_empty() {
            self.find.boxes[0] = Document::new(&document.slice(chosen));
            // The text is meant as it is, not as a pattern.
            self.find.options.regex = false;
        }
        self.find.origin = selection.start;
        self.query_changed();
        if command == Command::FindSelection {
            return self.jump(Jump::Next);
        }
        self.find.jump = None;
        self.find.open = true;
        self.find.replacing |= command == Command::FindReplace;
        self.focus_find(0);
        self.find.boxes[0].select_all();
    }

    pub(crate) fn focus_find(&mut self, index: usize) {
        self.close_popups();
        self.find.focus = Some(index);
    }

    fn close_find(&mut self) {
        self.find.jump = None;
        self.marked = None;
        self.find.open = false;
        self.find.focus = None;
        self.find.replacing = false;
    }

    pub(crate) fn toggle(&mut self, command: Command) {
        let options = &mut self.find.options;
        match command {
            Command::ToggleCase => options.case ^= true,
            Command::ToggleWord => options.word ^= true,
            _ => options.regex ^= true,
        }
        self.find.jump = None;
    }

    fn query_changed(&mut self) {
        let query = self.find.boxes[0].slice(0..self.find.boxes[0].len());
        if query != self.find.options.query {
            self.find.options.query = query;
            self.find.jump = Some((Jump::First, self.tab().id, self.acts));
        }
    }

    /// Goes to a match, as soon as the search for the current text is done.
    fn jump(&mut self, jump: Jump) {
        if self.find.options.query.is_empty() {
            self.message = "Nothing to search for yet".into();
            return;
        }
        self.find.jump = Some((jump, self.tab().id, self.acts));
        self.finish_jump();
    }

    fn searched(&self) -> Searched {
        (self.tab().id, self.tab().document.version(), self.find.options.clone())
    }

    /// Whether the matches describe what's on screen.
    pub(crate) fn matches_are_current(&self) -> bool {
        self.find.found.as_ref() == Some(&self.searched())
    }

    fn finish_jump(&mut self) {
        if !self.matches_are_current() {
            return;
        }
        let Some((jump, tab, acts)) = self.find.jump.take() else { return };
        // Another file can be there by now. And finding all takes the keyboard to the file, which
        // mustn't happen while you're typing in a box.
        if tab != self.tab().id || jump == Jump::All && acts != self.acts {
            return;
        }
        let ranges = &self.find.matches.ranges;
        if ranges.is_empty() {
            if jump != Jump::First {
                self.message = "No matches".into();
            }
            return;
        }
        let selection = self.tab().document.selections()[0].range();
        let from = |at: usize| ranges[ranges.partition_point(|range| range.start < at) % ranges.len()].clone();
        let target = match jump {
            Jump::First => from(self.find.origin),
            Jump::Next => from(selection.end),
            Jump::Previous => {
                let before = ranges.partition_point(|range| range.end <= selection.start);
                ranges[(before + ranges.len() - 1) % ranges.len()].clone()
            }
            Jump::All => {
                let all = ranges.iter().map(|range| Selection { anchor: range.start, head: range.end }).collect();
                self.tab_mut().document.set_selections(all);
                self.find.focus = None;
                return;
            }
        };
        if jump != Jump::First {
            self.find.origin = target.start;
        }
        self.tab_mut().document.set_selections(vec![Selection { anchor: target.start, head: target.end }]);
        self.tab_mut().reveal = true;
    }

    pub(crate) fn replace(&mut self, all: bool, window: &mut Window, cx: &mut Context<Self>) {
        if !self.find.open || !self.find.replacing {
            return self.open_find(Command::FindReplace);
        }
        let selection = self.tab().document.selections()[0].range();
        // The first press finds a match, and the next one replaces it.
        let on_match = self.matches_are_current() && self.find.matches.ranges.binary_search_by_key(&selection.start, |range| range.start)
            .is_ok_and(|index| self.find.matches.ranges[index] == selection);
        if !all && !on_match {
            return self.jump(Jump::Next);
        }
        if self.find.options.query.is_empty() {
            return;
        }
        let searched = self.searched();
        let (text, search) = (self.tab().document.snapshot(), self.find.options.clone());
        let with = self.find.boxes[1].slice(0..self.find.boxes[1].len());
        let working = cx.background_spawn(async move { search.replace(&text, &with, (!all).then_some(selection)) });
        cx.spawn_in(window, async move |this, cx| {
            let result = working.await;
            this.update(cx, |this, cx| {
                cx.notify();
                if this.searched() != searched {
                    this.message = "Nothing was replaced, because something changed meanwhile".into();
                    return;
                }
                let edits = match result {
                    Ok(edits) => edits,
                    Err(error) => return this.message = error,
                };
                let count = edits.len();
                this.end_completion();
                this.tab_mut().document.edit(edits);
                this.changed(this.active);
                if all {
                    this.message = format!("Replaced {count} {}", if count == 1 { "match" } else { "matches" });
                } else {
                    this.jump(Jump::Next);
                }
            })
            .ok();
        })
        .detach();
    }

    /// Starts any background work that's needed. Called before each frame is drawn.
    pub(crate) fn update_background(&mut self, cx: &mut Context<Self>) {
        self.update_colours(cx);
        self.update_symbols(cx);
        self.update_matches(cx);
        self.update_files(cx);
    }

    /// Tells the language servers about a file that you've just opened or saved, because looking for
    /// it takes longer and may not find it.
    fn tell_servers(&mut self, index: usize) {
        let tab = &self.tabs[index];
        let (Some(path), Some(stamp)) = (&tab.path, tab.disk) else { return };
        for (_, server) in self.servers.iter_mut().filter(|(key, _)| concerns(key, path)) {
            let change = match server.files.as_mut().and_then(|files| files.insert(path.clone(), stamp)) {
                None => FileChange::Added,
                Some(before) if before != stamp => FileChange::Changed,
                Some(_) => continue,
            };
            if let Some(client) = &server.client {
                client.files_changed(&[(path.clone(), change)]);
            }
        }
    }

    /// Tells the language servers which files were added, changed or removed.
    fn update_files(&mut self, cx: &mut Context<Self>) {
        for (key, server) in &mut self.servers {
            if !server.outdated || server.looking || server.client.is_none() {
                continue;
            }
            (server.outdated, server.looking) = (false, true);
            let (key, generation, before) = (key.clone(), server.generation, server.files.take());
            let (started, first) = (server.started, before.is_none());
            let folders = self.tabs.iter().filter_map(|tab| tab.path.as_deref()).filter(|path| concerns(&key, path)).filter_map(Path::parent);
            let open = folders.map(Path::to_path_buf).collect();
            let looking = cx.background_spawn({
                let (name, root) = key.clone();
                async move { languages::look_at_files(name, &root, open, before, started) }
            });
            cx.spawn(async move |this, cx| {
                let (files, changes) = looking.await;
                this.update(cx, |this, cx| {
                    let Some(server) = this.servers.get_mut(&key).filter(|server| server.generation == generation) else { return };
                    server.looking = false;
                    server.files = Some(files);
                    // The first look can take long, and misses what's added meanwhile.
                    server.outdated |= first;
                    if let Some(client) = &server.client {
                        client.files_changed(&changes);
                        // Pyright doesn't care about new files in folders that it leaves out, such as
                        // hidden ones, even if an open file imports them. This makes it look again.
                        if key.0 == "Python" && changes.iter().any(|(_, change)| *change == FileChange::Added) {
                            client.settings_changed();
                        }
                    }
                    if server.outdated {
                        cx.notify();
                    }
                })
                .ok();
            })
            .detach();
        }
    }

    fn update_matches(&mut self, cx: &mut Context<Self>) {
        let wanted = self.find.open || self.find.jump.is_some();
        if !wanted || self.find.running || self.matches_are_current() {
            return;
        }
        let searched = self.searched();
        let search = searched.2.clone();
        if search.query.is_empty() {
            self.find.matches = Matches { ranges: vec![], capped: false };
            self.find.error = None;
            self.find.found = Some(searched);
            return;
        }
        self.find.running = true;
        let text = self.tab().document.snapshot();
        let working = cx.background_spawn(async move { search.find(&text) });
        cx.spawn(async move |this, cx| {
            let result = working.await;
            this.update(cx, |this, cx| {
                this.find.running = false;
                // Drawing the next frame starts a new search if this one is already out of date.
                cx.notify();
                if this.searched() != searched {
                    return;
                }
                this.find.error = result.as_ref().err().cloned();
                this.find.matches = result.unwrap_or(Matches { ranges: vec![], capped: false });
                this.find.found = Some(searched);
                this.finish_jump();
            })
            .ok();
        })
        .detach();
    }

    /// Which match is selected, and how many there are.
    pub(crate) fn find_summary(&self) -> String {
        if let Some(error) = &self.find.error {
            return error.clone();
        }
        if self.find.options.query.is_empty() || !self.matches_are_current() {
            return String::new();
        }
        let (ranges, selection) = (&self.find.matches.ranges, self.tab().document.selections()[0].range());
        let total = if self.find.matches.capped { format!("over {MAX_MATCHES}") } else { ranges.len().to_string() };
        match ranges.binary_search_by_key(&selection.start, |range| range.start) {
            _ if ranges.is_empty() => "No matches".into(),
            Ok(index) if ranges[index] == selection => format!("{} of {total}", index + 1),
            _ => format!("{total} found"),
        }
    }

    // ---- Colours ----

    fn update_colours(&mut self, cx: &mut Context<Self>) {
        let tab = &mut self.tabs[self.active];
        let Some(colours) = &mut tab.colours else { return };
        if !colours.outdated || colours.parsing.is_some() {
            return;
        }
        if tab.document.len() > editor_syntax::MAX_BYTES {
            colours.tree = None;
            return;
        }
        colours.outdated = false;
        colours.parsing = Some(vec![]);
        let (id, colours_id, grammar, old, text) = (tab.id, colours.id, colours.grammar, colours.tree.clone(), tab.document.snapshot());
        let working = cx.background_spawn(async move { grammar.parse(&text, old.as_ref()) });
        cx.spawn(async move |this, cx| {
            let tree = working.await;
            this.update(cx, |this, cx| {
                let Some(index) = this.index_of(id) else { return };
                let Some(colours) = &mut this.tabs[index].colours else { return };
                // Saving under another name starts over.
                if colours.id != colours_id {
                    return;
                }
                let since = colours.parsing.take().unwrap_or_default();
                colours.tree = tree.map(|mut tree| {
                    since.iter().for_each(|change| follow(&mut tree, change));
                    tree
                });
                if index == this.active {
                    // Only now are the functions known.
                    this.refresh_goto();
                }
                cx.notify();
            })
            .ok();
        })
        .detach();
    }

    fn typed(&mut self, text: &str) {
        self.acts += 1;
        self.message.clear();
        self.hover = None;
        match self.front {
            Some(Page::Shortcuts) => return self.search_shortcuts(text),
            Some(Page::Settings | Page::Problems) => return self.input_document().insert(text),
            None => {}
        }
        if let Some(goto) = &mut self.goto {
            goto.input.insert(text);
            return self.update_goto();
        }
        if let Some((name, _)) = &mut self.rename {
            return name.insert(text);
        }
        if let Some(focus) = self.find.focus {
            self.find.boxes[focus].insert(text);
            return self.query_changed();
        }
        self.find.jump = None;
        if text == "`" && self.marked.is_none() && self.backtick_is_free() {
            self.tests.open ^= true;
            return;
        }
        let (language, _) = self.indentation();
        if self.marked.is_some() || !self.tab_mut().document.type_aligned(text, language) {
            self.tab_mut().document.insert(text);
        }
        self.tab_mut().reveal = true;
        self.changed(self.active);
        let last = text.chars().last().unwrap_or(' ');
        let word = is_in_names(last);
        if word || self.is_after_member_sign() {
            if word { self.filter_popup() } else { self.end_completion() }
            if self.tab().document.selections().len() == 1 {
                self.ask(Ask::Completion);
            }
        } else {
            self.end_completion();
        }
    }

    /// Whether the cursor is after something like `list.` or `std::`, where a name must follow.
    /// A single `:` or `>` ends something instead.
    fn is_after_member_sign(&self) -> bool {
        let document = &self.tab().document;
        let at = document.selections()[0].head;
        let before = document.slice(document.floor(at.saturating_sub(2))..at);
        before.ends_with('.') || self.indentation().0 == Indentation::Braces && (before == "::" || before == "->")
    }

    /// Whether Enter takes something from the list of completions.
    fn is_choosing(&self) -> bool {
        let Some(popup) = &self.popup else { return false };
        let typed = self.tab().document.slice(self.typed_word());
        // Of a list that opened by itself, only something that goes on from what you've typed,
        // and only if that isn't a name already.
        // clangd leaves out words of C++ itself, such as `false`.
        let is_word = CPP_WORDS.contains(&typed.as_str()) && self.tab().path.as_deref().and_then(languages::for_path).is_some_and(|language| language.name == "C++");
        let goes_on = !typed.is_empty() && !is_word && !popup.older && popup.fits[0] > Fit::SameLetters && popup.fits[popup.selected] < Fit::InOrder;
        (popup.moved || popup.asked || goes_on) && !popup.changes_nothing(&typed)
    }

    /// How this file is indented: the language's rules, and one step.
    fn indentation(&self) -> (Indentation, String) {
        let tab = self.tab();
        let extension = tab.path.as_ref().and_then(|path| path.extension()).map(|extension| extension.to_string_lossy().to_lowercase());
        let language = match extension.as_deref() {
            Some("py" | "pyi") => Indentation::Python,
            Some("c" | "h" | "cc" | "cpp" | "cxx" | "hpp" | "hh" | "hxx" | "json" | "js" | "ts" | "java" | "rs" | "go" | "css") => Indentation::Braces,
            _ => Indentation::Keep,
        };
        (language, if uses_tabs(&tab.document) { "\t".into() } else { look().tab.clone() })
    }

    /// Whether ` can show and hide the test panel here. Python and C++ only use it in
    /// comments and strings, where it's typed as usual.
    fn backtick_is_free(&self) -> bool {
        let tab = self.tab();
        if !tab.path.as_deref().is_some_and(editor_runner::can_run) {
            return false;
        }
        let [cursor] = tab.document.selections() else { return false };
        let at = cursor.range().start;
        if let Some(in_text) = tab.document.is_in_text(at, self.indentation().0) {
            return !in_text;
        }
        // Otherwise the colours know.
        let before = at.checked_sub(1).and_then(|at| self.style_at(tab.document.floor(at)));
        let after = if at < tab.document.len() { self.style_at(at) } else { None };
        let string = |style| matches!(style, Some(editor_syntax::Style::String | editor_syntax::Style::Escape));
        // Right after a comment still belongs to it. Right after a string doesn't.
        before != Some(editor_syntax::Style::Comment) && !(string(before) && string(after))
    }

    /// Must follow every change to a document, so its language server stays in step.
    pub(crate) fn changed(&mut self, index: usize) {
        let changes = self.tabs[index].document.take_changes();
        if changes.is_empty() {
            return;
        }
        self.edits += 1;
        self.tabs[index].wanted = true;
        // You're editing again, so don't run the tests later when it would be a surprise.
        self.tests.after_saving = None;
        self.sent += 1;
        self.tabs[index].sent = self.sent;
        let stray = self.tabs[index].path.as_deref().is_some_and(is_python) && has_stray_returns(&self.tabs[index].document);
        if stray && !self.tabs[index].stray_returns {
            self.disconnect(index);
            self.tabs[index].stray_returns = true;
        } else if !stray && self.tabs[index].stray_returns {
            self.connect(index);
        } else if let Some((client, path)) = self.client(index) {
            // Pyright doesn't count half of a line ending as a place in the text, so its copy could
            // become another one. It reads all of it again anyway.
            if is_python(path) {
                client.did_replace(path, self.sent, self.tabs[index].document.snapshot());
            } else {
                client.did_change(path, self.sent, &changes);
            }
        }
        // After a change anywhere else, such as typing over a selection, the list no longer knows what
        // to replace.
        let length = self.tabs[index].document.len();
        let fits = |popup: &Popup| changes.iter().all(|change| change.bytes.start >= popup.start && length - change.bytes.new_end == popup.rest);
        if self.popup.as_ref().is_some_and(|popup| !fits(popup)) {
            self.end_completion();
        }
        if let Some(colours) = &mut self.tabs[index].colours {
            if let Some(tree) = &mut colours.tree {
                changes.iter().for_each(|change| follow(tree, change));
            }
            if let Some(since) = &mut colours.parsing {
                since.extend(changes);
            }
            colours.outdated = true;
        }
    }

    // ---- Mouse ----

    pub(crate) fn mouse_down(&mut self, at: usize, clicks: usize, add: bool, extend: bool, cx: &mut Context<Self>) {
        self.close_popups();
        self.message.clear();
        self.find.focus = None;
        self.find.jump = None;
        let document = &mut self.tab_mut().document;
        let mut selection = Selection::cursor(at);
        if clicks == 2 {
            let word = document.word_at(at);
            selection = Selection { anchor: word.start, head: word.end };
        } else if clicks >= 3 {
            let line = document.line_of(at);
            selection = Selection { anchor: document.line_start(line), head: document.line_end(line) };
        } else if extend {
            selection.anchor = document.selections()[0].anchor;
        }
        let mut selections = if add { document.selections().to_vec() } else { vec![] };
        selections.push(selection);
        document.set_selections(selections);
        self.drag_from = (clicks == 1 && !add).then_some(selection.anchor);
        cx.notify();
    }

    pub(crate) fn mouse_drag(&mut self, at: usize, cx: &mut Context<Self>) {
        if let Some(anchor) = self.drag_from {
            let anchor = anchor.min(self.tab().document.len());
            let selection = Selection { anchor, head: at };
            // The hand can shake a little during a click.
            if self.tab().document.selections() != [selection] {
                self.acts += 1;
            }
            self.tab_mut().document.set_selections(vec![selection]);
            cx.notify();
        }
    }

    pub(crate) fn mouse_up(&mut self) {
        self.drag_from = None;
    }

    pub(crate) fn go_to_definition(&mut self, cx: &mut Context<Self>) {
        self.ask(Ask::Definition);
        cx.notify();
    }

    // ---- Language servers ----

    /// Tells the language server that a tab's text is in its file now.
    pub(crate) fn report_saved(&self, index: usize) {
        if let Some((client, path)) = self.client(index) {
            client.did_save(path);
        }
    }

    fn client(&self, index: usize) -> Option<(&Client, &Path)> {
        let tab = &self.tabs[index];
        Some((self.servers.get(tab.server.as_ref()?)?.client.as_ref()?, tab.path.as_deref()?))
    }

    /// Finds or starts the right server for a tab, and tells it about the file.
    fn connect(&mut self, index: usize) {
        let Some(path) = self.tabs[index].path.clone() else { return };
        let Some(language) = languages::for_path(&path) else { return };
        if self.tabs[index].document.len() > MAX_SERVER_BYTES {
            self.message = self.tabs[index].why_no_server();
            return;
        }
        self.tabs[index].stray_returns = is_python(&path) && has_stray_returns(&self.tabs[index].document);
        if self.tabs[index].stray_returns {
            return;
        }
        if language.name == "C++" {
            problems::prepare_cpp(&path);
        }
        let key = (language.name, language.root(&path));
        // Not if it has stopped. What it needs can be there by now.
        let running = self.servers.get(&key).is_some_and(|server| server.client.is_some());
        if !running {
            self.start_server(language, key.clone());
        }
        self.tabs[index].server = Some(key.clone());
        // It can be a new file, such as a problem you open for the first time, and its tests.
        if let Some(server) = self.servers.get_mut(&key) {
            server.outdated = true;
        }
        // A new one hasn't heard of the files that were opened before, when it couldn't start.
        for other in 0..self.tabs.len() {
            if other != index && (running || self.tabs[other].server.as_ref() != Some(&key)) {
                continue;
            }
            self.tabs[other].document.take_changes();
            self.sent += 1;
            self.tabs[other].sent = self.sent;
            if let Some((client, path)) = self.client(other) {
                client.did_open(path, language.id(path), self.sent, self.tabs[other].document.snapshot());
            }
        }
        // Only now, because Pyright doesn't care about files in some folders until they're open.
        self.tell_servers(index);
    }

    fn start_server(&mut self, language: &'static Language, key: ServerKey) {
        self.generation += 1;
        let generation = self.generation;
        let Some(program) = language.program() else {
            self.message = language.missing();
            return;
        };
        let args: Vec<String> = language.args.iter().map(|arg| arg.to_string()).collect();
        let (events, event_key) = (self.events.clone(), key.clone());
        let started = Client::start(program, &args, &languages::search_path(), &key.1, language.settings(), move |event| {
            let _ = events.unbounded_send((event_key.clone(), generation, event));
        });
        match started {
            Ok(client) => {
                self.servers.insert(key, Server::new(generation, Some(client)));
            }
            Err(error) => self.message = format!("Couldn't start the {} language server: {error}", language.name),
        }
    }

    fn disconnect(&mut self, index: usize) {
        if let Some((client, path)) = self.client(index) {
            client.did_close(path);
        }
        let tab = &mut self.tabs[index];
        tab.clear_problems();
        tab.stray_returns = false;
        if let Some(key) = tab.server.take()
            && !self.tabs.iter().any(|tab| tab.server.as_ref() == Some(&key))
        {
            self.servers.remove(&key);
        }
    }

    fn ask(&mut self, ask: Ask) {
        let document = &self.tab().document;
        let spaces = !uses_tabs(document);
        let request = |client: &Client, path: &Path, at: Position| match ask {
            Ask::Completion => client.completion(path, at),
            Ask::Hover => client.hover(path, at),
            Ask::Definition => client.definition(path, at),
            _ => client.formatting(path, look().tab.len(), spaces),
        };
        let kind = match ask {
            Ask::Completion => Ask::Completion,
            Ask::Hover => Ask::Hover,
            Ask::Definition => Ask::Definition,
            _ => Ask::Format,
        };
        self.ask_with(kind, request);
    }

    fn ask_with(&mut self, ask: Ask, request: impl FnOnce(&Client, &Path, Position) -> u64) {
        let at = self.cursor_of_main();
        let Some((client, path)) = self.client(self.active) else {
            if !matches!(ask, Ask::Completion) {
                self.message = self.tab().why_no_server();
            }
            return;
        };
        let id = request(client, path, at);
        let generation = self.servers[self.tab().server.as_ref().unwrap()].generation;
        // Only the newest request of each kind matters.
        self.pending.retain(|_, pending| std::mem::discriminant(&pending.ask) != std::mem::discriminant(&ask));
        let pending = Pending { ask, tab: self.tab().id, edits: self.edits, acts: self.acts, cursor: at };
        self.pending.insert((generation, id), pending);
    }

    fn cursor_of_main(&self) -> Position {
        let document = &self.tab().document;
        document.position(document.selections()[0].head)
    }

    fn server_event(&mut self, key: ServerKey, generation: u64, event: Event, window: &mut Window, cx: &mut Context<Self>) {
        if self.servers.get(&key).is_none_or(|server| server.generation != generation) {
            return;
        }
        cx.notify();
        match event {
            Event::Ready => {}
            Event::Diagnostics { path, version, items } => {
                let its = |tab: &&mut Tab| tab.path.as_ref() == Some(&path) && tab.server.as_ref() == Some(&key);
                let Some(tab) = self.tabs.iter_mut().find(its) else { return };
                // About older text, or it doesn't say. The server will send newer ones.
                if version.map_or(!items.is_empty(), |version| version != tab.sent) {
                    return;
                }
                let marks = items.iter().map(|item| tab.document.offset(item.range.start)..tab.document.offset(item.range.end)).collect();
                tab.document.set_marks(marks);
                tab.problems = items.into_iter().map(|item| (item.severity, item.message)).collect();
            }
            Event::Exited(log) => {
                self.servers.get_mut(&key).unwrap().client = None;
                // Nothing would take them away once they're fixed.
                self.tabs.iter_mut().filter(|tab| tab.server.as_ref() == Some(&key)).for_each(Tab::clear_problems);
                let reason = log.lines().last().unwrap_or("no reason given").to_string();
                self.message = format!("The {} language server stopped: {reason}", key.0);
            }
            Event::Response { id, result } => {
                let Some(pending) = self.pending.remove(&(generation, id)) else { return };
                if pending.edits != self.edits || pending.tab != self.tab().id {
                    if matches!(pending.ask, Ask::Rename(..) | Ask::Format) {
                        self.message = CANCELLED.into();
                    }
                    return;
                }
                // You're doing something else by now, such as typing in a box, so you stay there.
                if matches!(pending.ask, Ask::Definition) && pending.acts != self.acts {
                    return;
                }
                // Lists and descriptions belong where the cursor was.
                if matches!(pending.ask, Ask::Completion | Ask::Hover) && pending.cursor != self.cursor_of_main() {
                    return;
                }
                if matches!(pending.ask, Ask::Completion) && self.tab().document.selections().len() > 1 {
                    return;
                }
                match result {
                    Ok(value) => self.answered(pending.ask, value, window, cx),
                    Err(_) if matches!(pending.ask, Ask::Completion) => {}
                    Err(error) => self.message = error,
                }
            }
        }
    }

    fn answered(&mut self, ask: Ask, value: serde_json::Value, window: &mut Window, cx: &mut Context<Self>) {
        match ask {
            Ask::Completion => {
                let mut items = lsp::completions(&value);
                // Ranges that run backwards can't be meant, nor changes elsewhere around the cursor.
                let at = self.cursor_of_main();
                items.retain(|item| item.range.iter().chain(item.extra.iter().map(|edit| &edit.range)).all(|range| range.start <= range.end));
                items.retain(|item| item.extra.iter().all(|edit| edit.range.start >= at || edit.range.end <= at));
                let document = &self.tab().document;
                let cursor = document.selections()[0].head;
                let word = self.typed_word().start;
                let offer = |item: Completion| {
                    let places = |range: &Range<Position>| (document.offset_in_ending(range.start), document.offset_in_ending(range.end));
                    let replaces = item.range.as_ref().map(places).map(|(start, end)| (start.min(cursor), end.saturating_sub(cursor)));
                    let extra = item.extra.iter().map(|edit| {
                        let (start, end) = places(&edit.range);
                        // An import that goes right where you're typing comes before what you type.
                        let after = start >= cursor && end > replaces.map_or(word, |(start, _)| start);
                        let range = if after { start - cursor..end - cursor } else { start..end };
                        (after, Edit { range, text: edit.text.clone() })
                    });
                    Offer { replaces, extra: extra.collect(), item }
                };
                let items: Vec<Offer> = items.into_iter().map(offer).collect();
                let earlier = items.iter().flat_map(|offer| &offer.extra).filter(|(after, _)| !after).map(|(_, edit)| edit.range.end);
                let start = items.iter().filter_map(|offer| offer.replaces).map(|(start, _)| start).chain(earlier).fold(word, usize::max);
                let rest = document.len() - cursor;
                let asked = self.list_wanted == Some((self.tab().id, self.typed_word().start));
                // This may only bring the list up to date, so what you've picked stays.
                let picked = self.popup.as_ref().filter(|popup| popup.moved).map(|popup| popup.item(popup.selected).clone());
                let picked = picked.and_then(|picked| items.iter().position(|offer| offer.is_like(&picked)));
                let (shown, moved) = (picked.into_iter().collect(), picked.is_some());
                self.popup = Some(Popup { items, start, rest, shown, fits: vec![], selected: 0, begun: false, moved, asked, older: false });
                self.filter_popup();
            }
            Ask::Hover => {
                let text = lsp::hover_text(&value);
                if text.is_empty() {
                    self.message = "Nothing to show here".into();
                } else {
                    self.hover = Some(text);
                }
            }
            Ask::Definition => match lsp::locations(&value).into_iter().next() {
                Some(found) => self.open_then(found.path, Then::Definition(found.range.start), window, cx),
                None => self.message = "No definition found".into(),
            },
            Ask::Format => match lsp::text_edits(&value) {
                Some(mut edits) => {
                    let tab = self.tab();
                    let given = tab.path.as_deref().map_or(0, |path| problems::given_part(path, &tab.text()));
                    let own = tab.document.position(given);
                    edits.retain(|edit| given == 0 || (edit.range.start.line, edit.range.start.utf16) >= (own.line, own.utf16));
                    self.apply(self.active, edits);
                }
                None => self.message = NONSENSE.into(),
            },
            Ask::Rename(name, asked) => {
                let Some(files) = lsp::workspace_edit(&value).filter(|files| !files.is_empty()) else {
                    self.message = "That can't be renamed".into();
                    return;
                };
                let edits = self.edits;
                let here = self.tab().path.clone();
                let mut known: Vec<(PathBuf, Option<Stamp>)> = self.tabs.iter().filter_map(|tab| Some((tab.path.clone()?, tab.disk))).collect();
                // A drive can take long to answer.
                let looking = cx.background_spawn(async move {
                    let mut closed: Vec<(PathBuf, Document, Option<Stamp>)> = vec![];
                    let mut found = vec![];
                    for (path, version, edits) in files {
                        let path = std::fs::canonicalize(&path).unwrap_or(path);
                        if here.as_deref().is_some_and(|here| problems::are_separate(here, &path)) {
                            continue;
                        }
                        if known.iter().all(|(other, _)| *other != path) {
                            let (text, disk) = files::read(&path).map_err(|error| format!("Nothing was renamed, because {} couldn't be opened: {error}", path.display()))?;
                            closed.push((path.clone(), Document::new(&text), disk));
                            known.push((path.clone(), disk));
                        }
                        let other = Some(files::stamp(&path)).filter(|disk| !known.contains(&(path.clone(), *disk)));
                        found.push((path, version, edits, other));
                    }
                    Ok::<_, String>((found, closed))
                });
                cx.spawn(async move |this, cx| {
                    let looked = looking.await;
                    this.update(cx, |this, cx| {
                        cx.notify();
                        match looked {
                            _ if this.edits != edits => this.message = CANCELLED.into(),
                            Ok((files, closed)) => match this.merged(files) {
                                Ok(files) => this.rename_in(files, closed, &name, asked),
                                Err(error) => this.message = error,
                            },
                            Err(error) => this.message = error,
                        }
                    })
                    .ok();
                })
                .detach();
            }
        }
    }

    /// Pyright also lists a file under the name of a link to it, with the same edits.
    fn merged(&self, files: Vec<(PathBuf, Option<u64>, Vec<TextEdit>, Option<Option<Stamp>>)>) -> Result<Vec<Renamed>, String> {
        let mut merged: Vec<Renamed> = vec![];
        for (path, version, edits, disk) in files {
            // A version is of text that was open here, also if it's closed by now.
            let current = |version| self.tabs.iter().any(|tab| tab.path.as_ref() == Some(&path) && tab.sent == version);
            if !version.is_none_or(current) {
                return Err(format!("{} changed meanwhile, so nothing was renamed", path.file_name().unwrap_or_default().display()));
            }
            match merged.iter_mut().find(|(other, ..)| *other == path) {
                None => merged.push((path, edits, disk)),
                Some((_, there, _)) => {
                    let more: Vec<TextEdit> = edits.into_iter().filter(|edit| !there.contains(edit)).collect();
                    there.extend(more);
                }
            }
        }
        Ok(merged)
    }

    /// Renames in all of these files, or in none if one of them doesn't fit, because half a rename
    /// breaks the code. `closed` are the ones that weren't open yet.
    fn rename_in(&mut self, files: Vec<Renamed>, closed: Vec<(PathBuf, Document, Option<Stamp>)>, name: &str, asked: SystemTime) {
        // The text that's being written has the old name, and it's about to be another file.
        if self.tabs.iter().any(|tab| tab.saving.is_some() && tab.saving != tab.path) {
            self.message = "Nothing was renamed, because a file is still being saved. Try again in a moment.".into();
            return;
        }
        let mut new = vec![];
        for (path, document, disk) in closed {
            // You can have opened it meanwhile.
            if !self.has(&path) {
                new.push(self.new_tab(Some(path), document, disk));
            }
        }
        for (path, edits, disk) in &files {
            let tab = self.tabs.iter().chain(&new).find(|tab| tab.path.as_ref() == Some(path));
            // Its tab can have been saved as another file by now.
            if let Some(why) = tab.map_or(Some("changed meanwhile"), |tab| tab.refuses(edits, name, asked, *disk)) {
                self.message = format!("{} {why}, so nothing was renamed", path.file_name().unwrap_or_default().display());
                return;
            }
        }
        for tab in new {
            self.insert_tab(tab);
        }
        let message = match files.len() {
            1 if self.tab().path.as_ref() == Some(&files[0].0) => "Renamed in this file only".into(),
            1 => "Renamed in 1 file. Remember to save it.".into(),
            count => format!("Renamed in {count} files. Remember to save them all."),
        };
        for (path, edits, _) in files {
            if let Some(index) = self.tabs.iter().position(|tab| tab.path.as_ref() == Some(&path)) {
                self.apply(index, edits);
            }
        }
        self.message = message;
    }

    fn format(&mut self, window: &mut Window, cx: &mut Context<Self>) {
        let tab = self.tab();
        let formatter = tab.path.as_deref().and_then(languages::for_path).and_then(|language| language.formatter);
        let mut own_lines = None;
        if let Some(path) = tab.path.as_deref().filter(|path| problems::are_supplied_tests(path)) {
            let text = tab.text();
            let given = problems::given_part(path, &text);
            let Some(blank) = text[given..].find(|c: char| !c.is_whitespace()) else {
                self.message = "These tests came with the problem, so they stay as they are. Format is for tests of your own below them.".into();
                return;
            };
            own_lines = (given > 0).then(|| format!("--range={}-", tab.document.line_of(given + blank) + 1));
        }
        let (Some((name, args)), Some(path)) = (formatter, tab.path.clone()) else {
            // The tab size can have changed.
            tab.path.as_deref().inspect(|path| problems::prepare_cpp(path));
            return self.ask(Ask::Format);
        };
        let Some(program) = languages::find(name) else {
            self.message = format!("Formatting this file needs {name}");
            return;
        };
        let (id, version, text) = (tab.id, tab.document.version(), tab.document.snapshot());
        let this_one = (id, version, path.clone());
        if self.formatting.contains(&this_one) {
            return;
        }
        self.formatting.push(this_one.clone());
        let running = cx.background_spawn(async move {
            let text = text.to_string();
            let args: Vec<&str> = args[..1].iter().copied().chain(own_lines.as_deref()).chain(args[1..].iter().copied()).collect();
            let formatted = pipe(&program, &args, &path, text.clone(), Duration::from_secs(10))?;
            Ok::<_, String>(small_edits(&text, &formatted))
        });
        cx.spawn_in(window, async move |this, cx| {
            let result = running.await;
            this.update(cx, |this, cx| {
                this.formatting.retain(|running| *running != this_one);
                let current = |tab: &Tab| tab.document.version() == version && tab.path.as_ref() == Some(&this_one.2);
                match (result, this.index_of(id)) {
                    (Ok(edits), Some(index)) if current(&this.tabs[index]) && !edits.is_empty() => {
                        let document = &mut this.tabs[index].document;
                        // The last line can get a line end. That goes behind the cursor.
                        let end = document.len();
                        let on_code = !document.slice(document.line_start(document.line_count() - 1)..end).trim().is_empty();
                        let at_end = on_code && document.selections().last() == Some(&Selection::cursor(end));
                        document.edit(edits);
                        if at_end {
                            let text = document.snapshot().to_string();
                            let mut selections = document.selections().to_vec();
                            *selections.last_mut().unwrap() = Selection::cursor(text.trim_end().len());
                            document.place(selections);
                        }
                        this.end_completion();
                        this.changed(index);
                    }
                    (Err(error), Some(index)) if current(&this.tabs[index]) => this.message = format!("Couldn't format: {error}"),
                    _ => {}
                }
                cx.notify();
            })
            .ok();
        })
        .detach();
    }

    /// Applies a server's edits to a tab as one undo step.
    fn apply(&mut self, index: usize, edits: Vec<TextEdit>) -> bool {
        let document = &mut self.tabs[index].document;
        let Some(edits) = edits_in(document, &edits) else {
            self.message = NONSENSE.into();
            return false;
        };
        document.edit(edits);
        // A change that ended inside a line ending can leave a cursor there. If it didn't, the cursors
        // still know which column they came from.
        let at = |at: usize| at.min(document.line_end(document.line_of(at)));
        let selections: Vec<Selection> = document.selections().iter().map(|s| Selection { anchor: at(s.anchor), head: at(s.head) }).collect();
        if selections != document.selections() {
            document.set_selections(selections);
        }
        self.end_completion();
        self.changed(index);
        true
    }

    /// The part of a word before the cursor.
    fn typed_word(&self) -> Range<usize> {
        let document = &self.tab().document;
        let at = document.selections()[0].head;
        name_at(document, at).start..at
    }

    fn filter_popup(&mut self) {
        let word = self.typed_word();
        let typed = self.tab().document.slice(word.clone());
        let after_member_sign = self.is_after_member_sign();
        let Some(mut popup) = self.popup.take() else { return };
        popup.begun |= !typed.is_empty();
        let offers = !typed.is_empty() || (!popup.begun && (popup.asked || after_member_sign));
        // After deleting everything that was typed, there's nothing to complete.
        if !offers {
            self.end_completion();
            return;
        }
        let picked = popup.moved.then(|| popup.shown[popup.selected]);
        let document = &self.tab().document;
        let fits = popup.items.iter().enumerate().filter_map(|(i, Offer { item, replaces, .. })| {
            // What it replaces can be more than the word, such as the quotes around it.
            let more = replaces.into_iter().flat_map(|&(start, after)| [word.end, document.floor(word.end + after)].map(|end| document.slice(start..end)));
            let fit = std::iter::once(typed.clone()).chain(more).filter_map(|typed| Fit::of(&item.filter, &typed)).min();
            Some((fit?, i))
        });
        let mut fits: Vec<(Fit, usize)> = fits.collect();
        fits.sort();
        (popup.fits, popup.shown) = fits.into_iter().unzip();
        // What you've picked stays, as long as it fits.
        let row = picked.and_then(|picked| popup.shown.iter().position(|i| *i == picked));
        (popup.selected, popup.moved) = (row.unwrap_or(0), row.is_some());
        // Nothing to offer, or the word is already complete.
        if popup.shown.len() > 1 || popup.shown.len() == 1 && !popup.changes_nothing(&typed) {
            self.popup = Some(popup);
        }
    }

    /// Takes the one that was clicked. The list can have changed since it was drawn.
    pub(crate) fn take_completion(&mut self, offer: &Offer) {
        let Some(popup) = &mut self.popup else { return };
        if let Some(row) = (0..popup.shown.len()).find(|row| popup.item(*row).is_like(offer)) {
            popup.selected = row;
            self.accept_completion();
        }
    }

    fn accept_completion(&mut self) {
        let Some(popup) = self.popup.take() else { return };
        self.end_completion();
        // It was asked for at one place only.
        if self.tab().document.selections().len() > 1 {
            return;
        }
        let Offer { item, replaces, extra } = popup.item(popup.selected);
        let typed = self.typed_word();
        let document = &mut self.tabs[self.active].document;
        let (start, after) = replaces.unwrap_or((typed.start, 0));
        let start = start.min(typed.end);
        // In the middle of a word, its end isn't needed twice, as in `app|end` for `append`.
        let rest = typed.end..name_at(document, typed.end).end;
        let after = if after < rest.len() && item.text.ends_with(&document.slice(rest.clone())) { rest.len() } else { after };
        // Servers write "\n", and leave the indentation of the lines after the first one to us.
        let adapted = |text: &str, at: usize, indentation: &str| {
            let ending = document.line_ending(document.line_of(at));
            text.replace("\r\n", "\n").replace('\n', &format!("{ending}{indentation}"))
        };
        let before = document.slice(document.line_start(document.line_of(start))..start);
        let indentation = &before[..before.len() - before.trim_start_matches([' ', '\t']).len()];
        let text = adapted(&item.text, start, if item.as_is { "" } else { indentation });
        let main = Edit { range: start..document.floor(typed.end + after), text };
        let mut edits: Vec<Edit> = extra
            .iter()
            .map(|(after, edit)| {
                let base = if *after { typed.end } else { 0 };
                let range = base + edit.range.start..base + edit.range.end;
                Edit { text: adapted(&edit.text, range.start, ""), range }
            })
            .collect();
        // Text before it may change too, such as an import that's added, and then it moves.
        let earlier = edits.iter().filter(|edit| edit.range.end <= main.range.start);
        let shift: isize = earlier.map(|edit| edit.text.len() as isize - edit.range.len() as isize).sum();
        let end = main.range.start + main.text.len();
        edits.push(main);
        edits.sort_by_key(|edit| (edit.range.start, edit.range.end));
        // Never apply only part of a completion.
        let valid = edits.iter().all(|edit| edit.range.start <= edit.range.end && edit.range.end <= document.len())
            && edits.windows(2).all(|pair| pair[0].range.end <= pair[1].range.start);
        if !valid {
            self.message = "That completion doesn't make sense here, so it was ignored".into();
            return;
        }
        // Text after the cursor may be replaced too, so say where the cursor belongs.
        document.edit_to(edits, vec![Selection::cursor(end.strict_add_signed(shift))]);
        self.tab_mut().reveal = true;
        self.changed(self.active);
    }

    fn next_problem(&mut self) {
        let document = &mut self.tab_mut().document;
        let at = document.selections()[0].head;
        let mut starts: Vec<usize> = document.marks().iter().map(|mark| mark.start).collect();
        starts.sort();
        match starts.iter().find(|start| **start > at).or(starts.first()) {
            Some(start) => document.set_selections(vec![Selection::cursor(*start)]),
            None => self.message = "No problems found".into(),
        }
    }

    /// The problem at the main cursor, for the status bar.
    pub(crate) fn problem_here(&self) -> Option<&(Severity, String)> {
        let tab = self.tab();
        let at = tab.document.selections()[0].head;
        let here = tab.document.marks().iter().zip(&tab.problems).filter(|(mark, _)| mark.start <= at && at <= mark.end);
        here.min_by_key(|(_, problem)| problem.0).map(|(_, problem)| problem)
    }

    // ---- System text input ----
    // The system sees only the text around the cursor, so this stays fast in huge files.

    fn input_document(&mut self) -> &mut Document {
        if let (Some(Page::Problems), Some(screen)) = (self.front, &mut self.problems_screen) {
            return &mut screen.search;
        }
        match (self.front, &mut self.shortcuts, &mut self.settings) {
            (Some(Page::Shortcuts), Some(screen), _) => return &mut screen.search,
            (Some(Page::Settings), _, Some(screen)) => return &mut screen.address,
            _ => {}
        }
        if let Some(goto) = &mut self.goto {
            return &mut goto.input;
        }
        match (&mut self.rename, self.find.focus) {
            (Some((name, _)), _) => name,
            (None, Some(focus)) => &mut self.find.boxes[focus],
            (None, None) => &mut self.tabs[self.active].document,
        }
    }

    fn reading_document(&self) -> &Document {
        if let (Some(Page::Problems), Some(screen)) = (self.front, &self.problems_screen) {
            return &screen.search;
        }
        match (self.front, &self.shortcuts, &self.settings) {
            (Some(Page::Shortcuts), Some(screen), _) => return &screen.search,
            (Some(Page::Settings), _, Some(screen)) => return &screen.address,
            _ => {}
        }
        if let Some(goto) = &self.goto {
            return &goto.input;
        }
        match (&self.rename, self.find.focus) {
            (Some((name, _)), _) => name,
            (None, Some(focus)) => &self.find.boxes[focus],
            (None, None) => &self.tab().document,
        }
    }

    fn input_context(&self) -> (usize, String) {
        let document = self.reading_document();
        let cursor = document.selections()[0].range();
        let from = self.marked.as_ref().map_or(cursor.start, |marked| marked.start.min(cursor.start));
        let line = document.line_of(from);
        let start = document.floor(document.line_start(line).max(from.saturating_sub(1000)));
        let line_end = document.line_end(document.line_of(cursor.end));
        // A huge selection is reported only in part.
        let end = document.floor(line_end.min(from + 2000)).max(start);
        (start, document.slice(start..end))
    }

    /// The same as `input_range`, at every cursor: composed characters go to all of them, like
    /// ordinary typing. Only the first one if the others don't have the same text there.
    fn input_ranges(&self, range: Option<Range<usize>>) -> Vec<Range<usize>> {
        let document = self.reading_document();
        let first = self.input_range(range.clone());
        if range.is_none() && self.marked.is_none() {
            return document.selections().iter().map(Selection::range).collect();
        }
        let places: Vec<usize> = match &self.marked {
            Some(_) => self.marked_at.clone(),
            None => document.selections().iter().map(|selection| selection.range().start).collect(),
        };
        let Some(main) = places.first().copied() else { return vec![first] };
        let (before, text) = (first.start as isize - main as isize, document.slice(first.clone()));
        let ranges: Option<Vec<Range<usize>>> = places
            .iter()
            .map(|place| {
                let start = place.checked_add_signed(before)?;
                let end = start + first.len();
                let fits = end <= document.len() && document.floor(start) == start && document.floor(end) == end;
                (fits && document.slice(start..end) == text).then_some(start..end)
            })
            .collect();
        ranges.filter(|ranges| ranges.windows(2).all(|pair| pair[0].end <= pair[1].start)).unwrap_or_else(|| vec![first])
    }

    fn input_range(&self, range: Option<Range<usize>>) -> Range<usize> {
        let (base, text) = self.input_context();
        match range {
            Some(range) => base + from_utf16(&text, range.start)..base + from_utf16(&text, range.end),
            None => self.marked.clone().unwrap_or_else(|| self.reading_document().selections()[0].range()),
        }
    }
}

/// Runs a formatter: text in, formatted text out. It's stopped if it takes longer than `limit`.
fn pipe(program: &Path, args: &[&str], path: &Path, text: String, limit: Duration) -> Result<String, String> {
    use std::{os::unix::process::CommandExt, process::{Command, Stdio}, sync::mpsc::channel};
    let mut child = Command::new(program)
        .args(args)
        .arg(path)
        .arg("-")
        .current_dir(path.parent().unwrap_or(Path::new("/")))
        .stdin(Stdio::piped())
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .process_group(0)
        .spawn()
        .map_err(|error| error.to_string())?;
    let mut stdin = child.stdin.take().unwrap();
    let group = child.id() as i32;
    let (done, finished) = channel();
    // Write while reading, or both sides can end up waiting for each other. And another program can
    // keep the output open, so nothing waits for these.
    std::thread::spawn(move || std::io::Write::write_all(&mut stdin, text.as_bytes()));
    std::thread::spawn(move || done.send(child.wait_with_output()));
    let Ok(output) = finished.recv_timeout(limit) else {
        lsp::kill_group(group);
        return Err(format!("{} didn't answer", program.file_name().unwrap_or_default().display()));
    };
    let output = output.map_err(|error| error.to_string())?;
    if !output.status.success() {
        let log = String::from_utf8_lossy(&output.stderr);
        return Err(log.lines().next().unwrap_or("the formatter failed").to_string());
    }
    String::from_utf8(output.stdout).map_err(|error| error.to_string())
}

/// Whether there's no such file any more. Not for a problem's tests, because deleting those is how
/// you get the original ones back.
fn is_gone(path: &Path) -> bool {
    use std::io::ErrorKind::{NotADirectory, NotFound};
    let other = std::fs::metadata(path).map_or_else(|error| matches!(error.kind(), NotFound | NotADirectory), |found| !found.is_file());
    other && !problems::are_supplied_tests(path)
}

/// Replaces only the part that differs, so the cursor and scrolling mostly stay put.
pub(crate) fn smallest_edit(old: &str, new: &str) -> Option<Edit> {
    if old == new {
        return None;
    }
    let same = |(a, b): &(char, char)| a == b;
    let start: usize = old.chars().zip(new.chars()).take_while(same).map(|(c, _)| c.len_utf8()).sum();
    let end: usize = old[start..].chars().rev().zip(new[start..].chars().rev()).take_while(same).map(|(c, _)| c.len_utf8()).sum();
    Some(Edit { range: start..old.len() - end, text: new[start..new.len() - end].to_string() })
}

/// Replaces only the parts that differ, such as single spaces, so that every cursor stays at its code.
fn small_edits(old: &str, new: &str) -> Vec<Edit> {
    // With more differences than this, it's all replaced at once.
    const MOST: usize = 4000;
    // Words, spaces, and single characters of anything else.
    fn parts(text: &str) -> Vec<&str> {
        let kind = |c: char| if c.is_alphanumeric() || c == '_' { 1 } else if c == ' ' { 2 } else { 0 };
        let mut parts = vec![];
        let mut rest = text;
        while let Some(first) = rest.chars().next() {
            let same = |c: char| kind(first) != 0 && kind(c) == kind(first);
            let end = first.len_utf8() + rest[first.len_utf8()..].find(|c| !same(c)).unwrap_or(rest.len() - first.len_utf8());
            let (part, after) = rest.split_at(end);
            parts.push(part);
            rest = after;
        }
        parts
    }
    let (a, b) = (parts(old), parts(new));
    // Myers' way to find the fewest differences: how far each diagonal gets with `d` of them.
    let (n, m) = (a.len() as isize, b.len() as isize);
    let most = MOST.min(a.len() + b.len()) as isize;
    let at = |diagonal: isize| (diagonal + most + 1) as usize;
    let mut reached = vec![0isize; 2 * most as usize + 3];
    let mut before = vec![];
    let mut found = None;
    'all: for d in 0..=most {
        before.push(reached[at(-d - 1)..=at(d + 1)].to_vec());
        for k in (-d..=d).step_by(2) {
            let down = k == -d || (k != d && reached[at(k - 1)] < reached[at(k + 1)]);
            let mut x = if down { reached[at(k + 1)] } else { reached[at(k - 1)] + 1 };
            while x < n && x - k < m && a[x as usize] == b[(x - k) as usize] {
                x += 1;
            }
            reached[at(k)] = x;
            if x >= n && x - k >= m {
                found = Some(d);
                break 'all;
            }
        }
    }
    let Some(found) = found else { return smallest_edit(old, new).into_iter().collect() };
    // Back from the end: the parts that are in both.
    let (mut x, mut y) = (n, m);
    let mut same = vec![(n, m)];
    for d in (0..=found).rev() {
        let reached = |k: isize| before[d as usize][(k + d + 1) as usize];
        let k = x - y;
        let down = k == -d || (k != d && reached(k - 1) < reached(k + 1));
        let (from_x, from_y) = match (d, down) {
            (0, _) => (0, 0),
            (_, true) => (reached(k + 1), reached(k + 1) - k - 1),
            (_, false) => (reached(k - 1), reached(k - 1) - k + 1),
        };
        while x > from_x && y > from_y {
            (x, y) = (x - 1, y - 1);
            same.push((x, y));
        }
        (x, y) = (from_x, from_y);
    }
    let mut edits = vec![];
    let (mut x, mut y, mut start) = (0, 0, 0);
    for (next_x, next_y) in same.into_iter().rev() {
        let length: usize = a[x..next_x as usize].iter().map(|part| part.len()).sum();
        let text = b[y..next_y as usize].concat();
        if length > 0 || !text.is_empty() {
            edits.push(Edit { range: start..start + length, text });
        }
        let kept = a.get(next_x as usize).map_or(0, |part| part.len());
        (x, y, start) = (next_x as usize + 1, next_y as usize + 1, start + length + kept);
        if next_x == n {
            break;
        }
    }
    edits
}

fn colours(path: Option<&Path>, document: &Document) -> Option<Colours> {
    let grammar = path.and_then(Grammar::for_path).filter(|_| document.len() <= editor_syntax::MAX_BYTES)?;
    static NEXT: AtomicU64 = AtomicU64::new(0);
    Some(Colours { id: NEXT.fetch_add(1, Ordering::Relaxed), grammar, tree: None, parsing: None, outdated: true })
}

/// Marks text on the clipboard as whole lines, copied without selecting them.
const LINES: &str = "preon-lines";

fn copied(document: &Document, one_line: bool) -> ClipboardItem {
    if one_line || document.selections().iter().any(|selection| !selection.is_empty()) {
        return ClipboardItem::new_string(document.copy());
    }
    ClipboardItem::new_string_with_metadata(document.copy(), LINES.into())
}

/// Commands that work in any text, from a whole file to the find box. Returns whether
/// this was one of them.
pub(crate) fn edit_text(document: &mut Document, command: Command, page: isize, one_line: bool, cx: &mut App) -> bool {
    use Command::*;
    match command {
            Undo => {
                document.undo();
            }
            Redo => {
                document.redo();
            }
            Copy => cx.write_to_clipboard(copied(document, one_line)),
            Cut => {
                cx.write_to_clipboard(copied(document, one_line));
                document.cut();
            }
            Paste => {
                let item = cx.read_from_clipboard();
                let lines = item.as_ref().and_then(ClipboardItem::metadata).is_some_and(|about| about == LINES);
                match item.and_then(|item| item.text()) {
                    Some(text) if one_line => document.paste(text.lines().next().unwrap_or("")),
                    Some(text) if lines => document.paste_lines(&text),
                    Some(text) => document.paste(&text),
                    None => {}
                }
            }
            DeleteLeft => document.delete(Motion::Left),
            DeleteRight => document.delete(Motion::Right),
            DeleteWordLeft => document.delete(Motion::WordLeft),
            DeleteWordRight => document.delete(Motion::WordRight),
            DeleteLineStart => document.delete(Motion::LineStart),

            Left => document.move_all(Motion::Left, false),
            Right => document.move_all(Motion::Right, false),
            Up => document.move_all(Motion::Up, false),
            Down => document.move_all(Motion::Down, false),
            WordLeft => document.move_all(Motion::WordLeft, false),
            WordRight => document.move_all(Motion::WordRight, false),
            LineStart => document.move_all(Motion::LineStart, false),
            LineEnd => document.move_all(Motion::LineEnd, false),
            DocumentStart => document.move_all(Motion::DocumentStart, false),
            DocumentEnd => document.move_all(Motion::DocumentEnd, false),
            PageUp => document.move_all(Motion::Rows(-page), false),
            PageDown => document.move_all(Motion::Rows(page), false),
            SelectLeft => document.move_all(Motion::Left, true),
            SelectRight => document.move_all(Motion::Right, true),
            SelectUp => document.move_all(Motion::Up, true),
            SelectDown => document.move_all(Motion::Down, true),
            SelectWordLeft => document.move_all(Motion::WordLeft, true),
            SelectWordRight => document.move_all(Motion::WordRight, true),
            SelectLineStart => document.move_all(Motion::LineStart, true),
            SelectLineEnd => document.move_all(Motion::LineEnd, true),
            SelectDocumentStart => document.move_all(Motion::DocumentStart, true),
            SelectDocumentEnd => document.move_all(Motion::DocumentEnd, true),
            SelectAll => document.select_all(),
        _ => return false,
    }
    true
}

/// Where a tab from the last session goes among the others.
fn place_for(order: usize, others: impl Iterator<Item = Option<usize>>) -> usize {
    let others: Vec<Option<usize>> = others.collect();
    let next = others.iter().position(|other| other.is_some_and(|other| other > order));
    next.or_else(|| Some(others.iter().rposition(Option::is_some)? + 1)).unwrap_or(others.len())
}

fn to_utf16(text: &str, at: usize) -> usize {
    let mut at = at.min(text.len());
    while !text.is_char_boundary(at) {
        at -= 1;
    }
    text[..at].encode_utf16().count()
}

fn from_utf16(text: &str, target: usize) -> usize {
    let mut units = 0;
    for (i, c) in text.char_indices() {
        if units >= target {
            return i;
        }
        units += c.len_utf16();
    }
    text.len()
}

fn in_separate_tab(path: &Path) -> String {
    format!("Unsaved text of {} is in a separate tab", path.display())
}

/// Whether the start of the file indents with tabs.
fn uses_tabs(document: &Document) -> bool {
    (0..document.line_count().min(200)).any(|line| {
        let start = document.line_start(line);
        start < document.line_end(line) && document.slice(start..document.floor(start + 4).max(start)).starts_with('\t')
    })
}

fn selected_lines(document: &Document) -> Vec<usize> {
    let mut lines: Vec<usize> = document
        .selections()
        .iter()
        .flat_map(|selection| {
            let range = selection.range();
            let (first, last) = (document.line_of(range.start), document.line_of(range.end));
            // A selection that ends at the very start of a line doesn't include that line.
            let last = if last > first && document.line_start(last) == range.end { last - 1 } else { last };
            first..=last
        })
        .collect();
    lines.dedup();
    lines
}

fn indent(document: &mut Document) {
    let tabs = uses_tabs(document);
    let several = document.selections().iter().any(|s| document.line_of(s.range().start) != document.line_of(s.range().end));
    // Three clicks select a line without its end. Tab would replace all of it.
    let is_whole = |s: &Selection| {
        let line = document.line_of(s.range().start);
        !s.is_empty() && s.range() == (document.line_start(line)..document.line_end(line))
    };
    if !several && document.selections().iter().any(is_whole) {
        let whole: Vec<bool> = document.selections().iter().map(is_whole).collect();
        let steps = document.spaces_to_step(look().tab.len());
        let edits: Vec<Edit> = document.selections().iter().zip(&whole).zip(steps).map(|((s, whole), step)| {
            let (range, step) = (s.range(), if *whole { " ".repeat(look().tab.len()) } else { step });
            Edit { range: range.start..if *whole { range.start } else { range.end }, text: if tabs { "\t".into() } else { step } }
        }).collect();
        // All of the line stays selected, so another Tab goes on.
        let mut shift = 0isize;
        let after = document.selections().iter().zip(&edits).zip(whole).map(|((s, edit), whole)| {
            let start = edit.range.start.strict_add_signed(shift);
            shift += edit.text.len() as isize - edit.range.len() as isize;
            let end = if whole { s.range().end.strict_add_signed(shift) } else { start + edit.text.len() };
            if !whole { Selection::cursor(end) } else if s.head < s.anchor { Selection { anchor: end, head: start } } else { Selection { anchor: start, head: end } }
        }).collect();
        document.edit_to(edits, after);
    } else if several {
        let text = if tabs { "\t".to_string() } else { " ".repeat(look().tab.len()) };
        let edits = selected_lines(document)
            .into_iter()
            .filter(|line| document.line_start(*line) < document.line_end(*line))
            .map(|line| Edit { range: document.line_start(line)..document.line_start(line), text: text.clone() });
        document.edit(edits.collect());
    } else if tabs {
        document.insert("\t");
    } else {
        document.insert_to_step(look().tab.len());
    }
}

fn outdent(document: &mut Document) {
    let edits = selected_lines(document).into_iter().map(|line| {
        let (start, end) = (document.line_start(line), document.line_end(line));
        let head = document.slice(start..document.floor(end.min(start + look().tab.len())).max(start));
        let remove = if head.starts_with('\t') { 1 } else { head.len() - head.trim_start_matches(' ').len() };
        Edit { range: start..start + remove, text: String::new() }
    });
    document.edit(edits.collect());
}

impl Focusable for Workspace {
    fn focus_handle(&self, _: &App) -> FocusHandle {
        self.focus.clone()
    }
}

impl EntityInputHandler for Workspace {
    fn text_for_range(&mut self, range: Range<usize>, actual: &mut Option<Range<usize>>, _: &mut Window, _: &mut Context<Self>) -> Option<String> {
        let (_, text) = self.input_context();
        let range = from_utf16(&text, range.start)..from_utf16(&text, range.end);
        actual.replace(to_utf16(&text, range.start)..to_utf16(&text, range.end));
        Some(text.get(range)?.to_string())
    }

    fn selected_text_range(&mut self, _: bool, _: &mut Window, _: &mut Context<Self>) -> Option<UTF16Selection> {
        let (base, text) = self.input_context();
        let selection = self.reading_document().selections()[0];
        let range = selection.range();
        Some(UTF16Selection {
            range: to_utf16(&text, range.start - base)..to_utf16(&text, range.end - base),
            reversed: selection.head < selection.anchor,
        })
    }

    fn set_selected_text_range(&mut self, range: Range<usize>, _: &mut Window, cx: &mut Context<Self>) {
        let range = self.input_range(Some(range));
        self.input_document().set_selections(vec![Selection { anchor: range.start, head: range.end }]);
        cx.notify();
    }

    fn text_length_utf16(&mut self, _: &mut Window, _: &mut Context<Self>) -> Option<usize> {
        Some(self.input_context().1.encode_utf16().count())
    }

    fn marked_text_range(&self, _: &mut Window, _: &mut Context<Self>) -> Option<Range<usize>> {
        let marked = self.marked.clone()?;
        let (base, text) = self.input_context();
        Some(to_utf16(&text, marked.start - base)..to_utf16(&text, marked.end - base))
    }

    fn unmark_text(&mut self, _: &mut Window, cx: &mut Context<Self>) {
        self.marked = None;
        cx.notify();
    }

    fn replace_text_in_range(&mut self, range: Option<Range<usize>>, text: &str, window: &mut Window, cx: &mut Context<Self>) {
        // Ordinary typing goes to every cursor. The system names a range only when it's
        // replacing something, such as the end of a composed character.
        if range.is_some() || self.marked.is_some() {
            let composed = self.marked.is_some();
            let ranges = self.input_ranges(range);
            // Either way it's not a key on its own, which could mean something else.
            self.marked = ranges.first().cloned();
            let selections = ranges.into_iter().map(|range| Selection { anchor: range.start, head: range.end });
            let document = self.input_document();
            // First, because moving the cursor ends the typing.
            if composed { document.finish_composing() } else { document.correct_typing() }
            document.set_selections(selections.collect());
        }
        self.typed(text);
        self.marked = None;
        window.notify_text_input_changed(&self.focus);
        cx.notify();
    }

    fn replace_and_mark_text_in_range(&mut self, range: Option<Range<usize>>, text: &str, selected: Option<Range<usize>>, window: &mut Window, cx: &mut Context<Self>) {
        self.acts += 1;
        self.end_completion();
        let ranges = self.input_ranges(range);
        // Where each one is once the ones before it are replaced.
        let mut starts = vec![];
        let mut shift = 0isize;
        for range in &ranges {
            starts.push(range.start.strict_add_signed(shift));
            shift += text.len() as isize - range.len() as isize;
        }
        let continues = self.marked.is_some();
        let document = self.input_document();
        document.compose(ranges.into_iter().map(|range| Edit { range, text: text.to_string() }).collect(), continues);
        let within = selected.map_or(text.len()..text.len(), |s| from_utf16(text, s.start)..from_utf16(text, s.end));
        document.set_selections(starts.iter().map(|start| Selection { anchor: start + within.start, head: start + within.end }).collect());
        self.marked = (!text.is_empty()).then_some(starts[0]..starts[0] + text.len());
        self.marked_at = starts;
        if self.goto.is_some() {
            self.update_goto();
        } else if self.front.is_some() {
            // The list is filtered as it's drawn.
        } else if self.rename.is_none() && self.find.focus.is_none() {
            self.tab_mut().reveal = true;
            self.changed(self.active);
        } else {
            self.query_changed();
        }
        window.notify_text_input_changed(&self.focus);
        cx.notify();
    }

    fn bounds_for_range(&mut self, _: Range<usize>, _: Bounds<Pixels>, _: &mut Window, _: &mut Context<Self>) -> Option<Bounds<Pixels>> {
        let in_box = self.front.is_some() || self.goto.is_some() || self.rename.is_some() || self.find.focus.is_some();
        let caret = if in_box { self.box_caret } else { self.caret };
        Some(Bounds::new(caret, gpui::size(gpui::px(2.), gpui::px(look().line_height))))
    }

    fn selection_bounds_for_range(&mut self, range: Range<usize>, bounds: Bounds<Pixels>, window: &mut Window, cx: &mut Context<Self>) -> Vec<Bounds<Pixels>> {
        self.bounds_for_range(range, bounds, window, cx).into_iter().collect()
    }

    fn character_index_for_point(&mut self, _: Point<Pixels>, _: &mut Window, _: &mut Context<Self>) -> Option<usize> {
        None
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use gpui::{TestAppContext, VisualTestContext};
    use serde_json::json;

    fn with<'a>(cx: &'a mut TestAppContext, text: &str) -> (gpui::Entity<Workspace>, &'a mut VisualTestContext) {
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        workspace.update(cx, |w, _| w.add_tab(None, Document::new(text), None));
        (workspace, cx)
    }

    fn list(range: [usize; 2], text: &str) -> serde_json::Value {
        json!([{ "label": text, "textEdit": { "newText": text, "range": {
            "start": { "line": 0, "character": range[0] }, "end": { "line": 0, "character": range[1] } } } }])
    }

    #[gpui::test]
    fn closing_the_last_tab_leaves_nothing_open(cx: &mut TestAppContext) {
        cx.update(|cx| drop(keymap::load(cx)));
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        cx.update(|window, cx| window.focus(&workspace.focus_handle(cx), cx));
        let check = |cx: &mut gpui::VisualTestContext, nothing: bool, tabs: usize| {
            workspace.read_with(cx, |w, _| assert_eq!((w.nothing_open(), w.tabs.len()), (nothing, tabs)));
        };
        check(cx, true, 1);
        // The first new file uses the empty tab that was there. The second needs its own.
        cx.simulate_keystrokes("cmd-n");
        check(cx, false, 1);
        cx.simulate_keystrokes("cmd-n");
        check(cx, false, 2);
        cx.simulate_keystrokes("cmd-w cmd-w");
        check(cx, true, 1);
        cx.simulate_keystrokes("cmd-w");
        check(cx, true, 1);
        // Typing starts a file, which stays even if you undo it all.
        cx.simulate_input("a");
        check(cx, false, 1);
        workspace.read_with(cx, |w, _| assert_eq!(w.text(), "a"));
        cx.simulate_keystrokes("cmd-z");
        check(cx, false, 1);
    }

    #[gpui::test]
    fn settings_open_from_the_keyboard(cx: &mut TestAppContext) {
        cx.update(|cx| drop(keymap::load(cx)));
        let (workspace, cx) = with(cx, "one\ntwo");
        workspace.update(cx, |w, _| w.tab_mut().document.set_selections(vec![Selection::cursor(5)]));
        cx.update(|window, cx| window.focus(&workspace.focus_handle(cx), cx));
        for (keys, page) in [("cmd-,", Some(Page::Settings)), ("escape", None), ("cmd-k cmd-s", Some(Page::Shortcuts)), ("escape", None)] {
            cx.simulate_keystrokes(keys);
            workspace.read_with(cx, |w, _| assert_eq!(w.front, page, "{keys}"));
        }
        // What isn't about the text of a file works on every screen.
        for screen in [Command::Settings, Command::Keybindings, Command::Problems] {
            for keys in ["cmd-p", "cmd-shift-p", "cmd-r", "cmd-l", "cmd-k cmd-o"] {
                workspace.update_in(cx, |w, window, cx| w.run(&Run(screen), window, cx));
                cx.simulate_keystrokes(keys);
                let chosen = cx.did_prompt_for_paths();
                workspace.read_with(cx, |w, _| {
                    let there = match keys { "cmd-l" => (w.front == Some(Page::Problems)) == (screen != Command::Problems), "cmd-k cmd-o" => chosen, _ => w.goto.is_some() };
                    assert!(there, "{keys} on {screen:?}");
                });
                if chosen { cx.simulate_path_prompt_response(|_| None); }
                workspace.update(cx, |w, _| (w.goto, w.front) = (None, None));
            }
            // And what is about it still can't change what you don't see.
            workspace.update_in(cx, |w, window, cx| {
                w.run(&Run(screen), window, cx);
                w.run(&Run(Command::MoveLineUp), window, cx);
                assert!(w.front.is_some());
                assert_eq!((w.text().as_str(), w.tab().document.selections()), ("one\ntwo", &[Selection::cursor(5)][..]));
                w.front = None;
            });
        }
    }

    #[gpui::test]
    fn completion_replaces_the_whole_range(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "foobar;");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections(vec![Selection::cursor(2)]);
            w.answered(Ask::Completion, list([0, 6], "food"), window, cx);
            w.typed("o"); // The list stays open while you type.
            w.accept_completion();
            assert_eq!(w.text(), "food;");
            assert_eq!(w.cursor().utf16, 4);
        });
    }

    /// The text after opening a list, doing something, and pressing Enter.
    fn enter_after(cx: &mut TestAppContext, path: &str, text: &str, item: &str, act: impl FnOnce(&mut Workspace, &mut Window, &mut Context<Workspace>)) -> String {
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().path = Some(path.into());
            w.typed(text);
            w.answered(Ask::Completion, json!([{ "label": item }, { "label": "Zebra" }]), window, cx);
            act(w, window, cx);
            w.run(&Run(Command::Newline), window, cx);
            w.text()
        })
    }

    #[gpui::test]
    fn enter_starts_a_new_line_unless_you_are_choosing(cx: &mut TestAppContext) {
        let nothing = |_: &mut Workspace, _: &mut Window, _: &mut Context<Workspace>| {};
        for (path, text, wanted) in [
            ("/a.py", "if x:", "if x:\n    "), ("/a.py", "def f() ->", "def f() ->\n"), ("/a.cpp", "case 1:", "case 1:\n    "),
            ("/a.cpp", "template <typename T>", "template <typename T>\n"), ("/a.py", "# done.", "# done.\n"),
        ] {
            assert_eq!(enter_after(cx, path, text, "False", nothing), wanted, "{text}");
        }
        // What's there already doesn't need completing.
        assert_eq!(enter_after(cx, "/a.py", "pass", "pass", nothing), "pass\n");
        // But a word that's begun does, and so does something that you moved to.
        assert_eq!(enter_after(cx, "/a.py", "Fal", "False", nothing), "False");
        assert_eq!(enter_after(cx, "/a.py", "x.", "real", |w, window, cx| w.run(&Run(Command::Down), window, cx)), "x.real");
        assert_eq!(enter_after(cx, "/a.py", "x.", "real", |w, window, cx| {
            w.run(&Run(Command::Complete), window, cx);
            w.answered(Ask::Completion, json!([{ "label": "imag" }]), window, cx);
        }), "x.imag");
        // Deleting everything that was typed leaves nothing to complete.
        let delete = |w: &mut Workspace, window: &mut Window, cx: &mut Context<Workspace>| for _ in 0..3 { w.run(&Run(Command::DeleteLeft), window, cx) };
        assert_eq!(enter_after(cx, "/a.py", "val", "ValueError", delete), "\n");
        assert_eq!(enter_after(cx, "/a.py", "x.val", "value", delete), "x.\n");
        assert_eq!(enter_after(cx, "/a.py", "val", "ValueError", |w, window, cx| {
            w.run(&Run(Command::Down), window, cx);
            delete(w, window, cx);
        }), "\n");
        assert_eq!(enter_after(cx, "/a.py", "x.val", "value", |w, window, cx| {
            w.run(&Run(Command::Down), window, cx);
            delete(w, window, cx);
        }), "x.\n");
        // Also of a list that you asked for before typing anything.
        assert_eq!(enter_after(cx, "/a.py", "", "ValueError", |w, window, cx| {
            w.run(&Run(Command::Complete), window, cx);
            w.answered(Ask::Completion, json!([{ "label": "ValueError" }]), window, cx);
            assert!(w.popup.is_some());
            w.typed("v");
            w.run(&Run(Command::DeleteLeft), window, cx);
        }), "\n");
    }

    #[gpui::test]
    fn deleting_past_what_a_completion_replaces_closes_the_list(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "ab f");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections(vec![Selection::cursor(4)]);
            w.answered(Ask::Completion, list([3, 4], "foo"), window, cx);
            for _ in 0..2 { w.run(&Run(Command::DeleteLeft), window, cx); }
            assert!(w.popup.is_none());
        });
    }

    #[gpui::test]
    fn completions_that_make_no_sense_change_nothing(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "aaaa f");
        workspace.update_in(cx, |w, window, cx| {
            let range = |from: usize, to: usize| json!({ "start": { "line": 0, "character": from }, "end": { "line": 0, "character": to } });
            for others in [[(0, 5), (0, 5)], [(5, 6), (0, 0)]] {
                w.tab_mut().document.set_selections(vec![Selection::cursor(6)]);
                let extra: Vec<_> = others.iter().map(|(from, to)| json!({ "range": range(*from, *to), "newText": "" })).collect();
                w.answered(Ask::Completion, json!([{ "label": "foo", "textEdit": { "newText": "foo", "range": range(5, 6) }, "additionalTextEdits": extra }]), window, cx);
                w.accept_completion();
                assert_eq!(w.text(), "aaaa f", "{others:?}");
                assert!(w.message().contains("doesn't make sense"));
            }
            // Backwards ones aren't even offered.
            for (main, other) in [((6, 5), (0, 0)), ((5, 6), (5, 3)), ((5, 6), (6, 2))] {
                let extra = json!([{ "range": range(other.0, other.1), "newText": "" }]);
                w.answered(Ask::Completion, json!([{ "label": "foo", "textEdit": { "newText": "foo", "range": range(main.0, main.1) }, "additionalTextEdits": extra }]), window, cx);
                assert!(w.popup.is_none(), "{main:?} {other:?}");
            }
        });
    }

    #[gpui::test]
    fn the_cursor_stays_after_a_completion_that_adds_an_import(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "Pat");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections(vec![Selection::cursor(3)]);
            let range = |from: usize, to: usize| json!({ "start": { "line": 0, "character": from }, "end": { "line": 0, "character": to } });
            let item = json!([{ "label": "Path", "textEdit": { "newText": "Path", "range": range(0, 3) },
                "additionalTextEdits": [{ "range": range(0, 0), "newText": "from pathlib import Path\n\n" }] }]);
            w.answered(Ask::Completion, item, window, cx);
            w.accept_completion();
            w.typed("(");
            assert_eq!(w.text(), "from pathlib import Path\n\nPath(");
        });
    }

    #[gpui::test]
    fn a_rename_never_starts_from_text_that_moved(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "\n\nfirst\nother");
        workspace.update_in(cx, |w, window, cx| {
            let key: ServerKey = ("C++", PathBuf::from("/"));
            let client = Client::start("/bin/cat", &[], std::ffi::OsStr::new(""), Path::new("/"), json!({}), |_| {}).unwrap();
            w.servers.insert(key.clone(), Server::new(9, Some(client)));
            (w.tab_mut().server, w.tab_mut().path) = (Some(key), Some("/a.cpp".into()));
            w.tab_mut().document.set_selections(vec![Selection::cursor(2)]);
            for moves in [false, true] {
                w.run(&Run(Command::Rename), window, cx);
                assert!(w.rename.is_some());
                if moves {
                    // Such as formatting that was still running.
                    w.apply(w.active, vec![TextEdit { range: Position { line: 0, utf16: 0 }..Position { line: 1, utf16: 0 }, text: String::new() }]);
                }
                w.typed("renamed");
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.pending.drain().count(), !moves as usize);
                assert_eq!(w.message().starts_with("Cancelled"), moves, "{}", w.message());
            }
        });
    }

    #[gpui::test]
    fn completed_lines_fit_into_the_file(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| {
            let start = json!({ "line": 0, "character": 0 });
            let extra = json!([{ "range": { "start": start, "end": start }, "newText": "import a\n" }]);
            for (mode, ending, expected) in [(json!(null), "\n", "\n    f:\n      pass"), (json!(1), "\n", "\n    f:\n  pass"), (json!(null), "\r\n", "\r\n    f:\r\n      pass")] {
                w.tab_mut().document = Document::new(&format!("x{ending}      "));
                // Not what's after the cursor.
                let at = w.tab().document.len() - 2;
                w.tab_mut().document.set_selections(vec![Selection::cursor(at)]);
                w.typed("f");
                w.answered(Ask::Completion, json!([{ "label": "f", "insertText": "f:\n  pass", "insertTextMode": mode, "additionalTextEdits": extra }]), window, cx);
                w.accept_completion();
                assert_eq!(w.text(), format!("import a{ending}x{expected}  "));
                w.typed("|");
                assert!(w.text().ends_with("pass|  "), "{:?}", w.text());
            }
        });
    }

    #[gpui::test]
    fn completions_replace_all_of_a_name(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| {
            for (typed, last, name) in [("col·", "l", "col·leccio"), ("हिन्", "द", "हिन्दी"), ("cafe", "\u{301}", "cafe\u{301}s")] {
                w.tab_mut().document = Document::new("");
                w.typed(typed);
                w.answered(Ask::Completion, json!([{ "label": name }]), window, cx);
                // The list stays open.
                w.typed(last);
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.text(), name);
            }
        });
    }

    #[gpui::test]
    fn escape_also_drops_a_list_on_its_way(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "fo");
        workspace.update_in(cx, |w, window, cx| {
            let key: ServerKey = ("C++", PathBuf::from("/"));
            w.tab_mut().document.set_selections(vec![Selection::cursor(2)]);
            for (open, find) in [(false, false), (true, false), (false, true)] {
                w.servers.insert(key.clone(), Server::new(9, None));
                for (id, ask) in [(1, Ask::Completion), (2, Ask::Hover)] {
                    w.pending.insert((9, id), Pending { ask, tab: w.tab().id, edits: w.edits, acts: w.acts, cursor: w.cursor() });
                }
                if open {
                    w.answered(Ask::Completion, list([0, 2], "foo"), window, cx);
                }
                // It takes the key first.
                if find { w.run(&Run(Command::Find), window, cx); }
                w.run(&Run(Command::Cancel), window, cx);
                w.server_event(key.clone(), 9, Event::Response { id: 1, result: Ok(list([0, 2], "foo")) }, window, cx);
                w.server_event(key.clone(), 9, Event::Response { id: 2, result: Ok(json!({ "contents": "text" })) }, window, cx);
                assert!(w.popup.is_none() && w.hover.is_none(), "{open} {find}");
            }
        });
    }

    #[gpui::test]
    fn completing_needs_a_single_cursor(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "al\nal");
        workspace.update_in(cx, |w, window, cx| {
            let key: ServerKey = ("C++", PathBuf::from("/"));
            w.servers.insert(key.clone(), Server::new(9, None));
            let both = vec![Selection::cursor(2), Selection::cursor(5)];
            w.tab_mut().document.set_selections(both.clone());
            w.run(&Run(Command::Complete), window, cx);
            assert!(w.message().contains("one cursor"), "{}", w.message());
            // Nor if the others come while it's on its way, or while it's open.
            w.pending.insert((9, 1), Pending { ask: Ask::Completion, tab: w.tab().id, edits: w.edits, acts: w.acts, cursor: w.cursor() });
            w.server_event(key, 9, Event::Response { id: 1, result: Ok(list([0, 2], "alpha")) }, window, cx);
            assert!(w.popup.is_none());
            w.answered(Ask::Completion, list([0, 2], "alpha"), window, cx);
            w.accept_completion();
            assert_eq!((w.text().as_str(), w.tab().document.selections()), ("al\nal", &both[..]));
        });
    }

    /// Without waiting until the whole folder has been looked at, which may not even find it.
    #[gpui::test]
    fn servers_hear_of_a_file_as_soon_as_you_save_or_open_it(cx: &mut TestAppContext) {
        let folder = std::env::temp_dir().join(format!("editor-heard-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let folder = folder.canonicalize().unwrap();
        for name in ["main.py", "other.py"] { std::fs::write(folder.join(name), "a = 1\n").unwrap(); }
        let (workspace, cx) = with(cx, "");
        let key: ServerKey = ("Python", folder.clone());
        let fake = concat!(env!("CARGO_MANIFEST_DIR"), "/tests/fake/server.py").to_string();
        let client = Client::start("python3", &[fake], &languages::search_path(), &folder, json!({}), |_| {}).unwrap();
        workspace.update(cx, |w, _| w.servers.insert(key.clone(), Server { looking: true, ..Server::new(9, Some(client)) }));
        let open = |cx: &mut VisualTestContext, name: &str| {
            workspace.update_in(cx, |w, window, cx| w.open(folder.join(name), window, cx));
            cx.run_until_parked();
        };
        let save = |cx: &mut VisualTestContext, text: &str| {
            workspace.update_in(cx, |w, window, cx| { w.typed(text); w.run(&Run(Command::Save), window, cx); });
            cx.run_until_parked();
        };
        open(cx, "main.py");
        open(cx, "new.py");
        save(cx, "b = 1");
        workspace.update(cx, |w, _| w.servers.get_mut(&key).unwrap().files = Some(HashMap::new()));
        open(cx, "other.py");
        save(cx, "b = 1");
        // One that it knows already.
        workspace.update_in(cx, |w, window, cx| w.close_tab(w.active, window, cx));
        open(cx, "other.py");
        save(cx, "c = 1");
        let deadline = std::time::Instant::now() + Duration::from_secs(20);
        let log = loop {
            let log = std::fs::read_to_string(folder.join("fake.log")).unwrap_or_default();
            if log.matches("didSave other.py").count() == 2 && log.ends_with("2 other.py\n") { break log; }
            assert!(std::time::Instant::now() < deadline, "{log}");
            std::thread::sleep(Duration::from_millis(10));
        };
        let heard: Vec<_> = log.lines().filter_map(|line| line.strip_prefix("workspace/didChangeWatchedFiles ")).collect();
        assert_eq!(heard, ["1 main.py", "1 new.py", "1 other.py", "2 other.py", "2 other.py"]);
        std::fs::remove_dir_all(folder).unwrap();
    }

    /// Its folder can have been listed before it was there.
    #[gpui::test]
    fn a_file_added_during_the_first_look_is_noticed(cx: &mut TestAppContext) {
        let folder = std::env::temp_dir().join(format!("editor-during-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let folder = folder.canonicalize().unwrap();
        let (workspace, cx) = with(cx, "");
        let key: ServerKey = ("Python", folder.clone());
        let client = Client::start("/bin/cat", &[], std::ffi::OsStr::new(""), &folder, json!({}), |_| {}).unwrap();
        // Without its client, it isn't looked at again before the file is there.
        let client = workspace.update(cx, |w, cx| {
            w.servers.insert(key.clone(), Server::new(9, Some(client)));
            w.update_files(cx);
            w.servers.get_mut(&key).unwrap().client.take()
        });
        let known = |cx: &mut VisualTestContext| workspace.read_with(cx, |w, _| w.servers[&key].files.as_ref().map(|files| files.len()));
        while known(cx).is_none() { assert!(cx.executor().tick()); }
        assert_eq!(known(cx), Some(0));
        std::fs::write(folder.join("helper.py"), "").unwrap();
        workspace.update(cx, |w, cx| {
            w.servers.get_mut(&key).unwrap().client = client;
            cx.notify();
        });
        cx.run_until_parked();
        assert_eq!(known(cx), Some(1));
        std::fs::remove_dir_all(folder).unwrap();
    }

    #[gpui::test]
    fn a_rename_waits_for_a_file_that_gets_another_name(cx: &mut TestAppContext) {
        let folder = std::env::temp_dir().join(format!("editor-moving-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let (path, copy) = (folder.canonicalize().unwrap().join("a.h"), folder.canonicalize().unwrap().join("copy.h"));
        std::fs::write(&path, "int f;\n").unwrap();
        let (workspace, cx) = with(cx, "");
        cx.executor().allow_parking();
        workspace.update_in(cx, |w, window, cx| w.open(path.clone(), window, cx));
        cx.run_until_parked();
        let rename = |w: &mut Workspace, window: &mut Window, cx: &mut Context<Workspace>| {
            let edit = json!([{ "range": { "start": { "line": 0, "character": 4 }, "end": { "line": 0, "character": 5 } }, "newText": "g" }]);
            w.answered(Ask::Rename("f".into(), SystemTime::now()), json!({ "changes": { format!("file://{}", path.display()): edit } }), window, cx);
        };
        workspace.update_in(cx, |w, window, cx| {
            w.write(w.active, copy.clone(), Over::Agreed(None), SystemTime::now(), window, cx);
            rename(w, window, cx);
            w.rename_in(vec![(path.clone(), vec![], None)], vec![], "f", SystemTime::now());
            assert!(w.message().contains("still being saved"), "{}", w.message());
        });
        cx.run_until_parked();
        workspace.update(cx, |w, _| {
            assert_eq!((w.tab().path.as_ref(), w.text(), w.is_modified()), (Some(&copy), "int f;\n".into(), false));
            // It's another file by now.
            w.rename_in(vec![(path.clone(), vec![], None)], vec![], "f", SystemTime::now());
            assert_eq!(w.message(), "a.h changed meanwhile, so nothing was renamed");
        });
        // An ordinary save doesn't matter.
        workspace.update_in(cx, |w, window, cx| w.open(path.clone(), window, cx));
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            w.save(w.active, window, cx);
            rename(w, window, cx);
        });
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!(w.text(), "int g;\n", "{}", w.message()));
        cx.run_until_parked();
        std::fs::remove_dir_all(folder).unwrap();
    }

    #[gpui::test]
    fn a_deleted_file_that_was_open_isnt_lost(cx: &mut TestAppContext) {
        let folder = std::env::temp_dir().join(format!("editor-deleted-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let file = folder.canonicalize().unwrap().join("a.txt");
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        cx.executor().allow_parking();
        let open = |cx: &mut VisualTestContext| {
            std::fs::write(&file, "mine").unwrap();
            workspace.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
            cx.run_until_parked();
        };
        // It's still there.
        open(cx);
        workspace.update(cx, |w, cx| w.look_for_gone_files(cx));
        cx.run_until_parked();
        assert!(!workspace.read_with(cx, |w, _| w.is_modified()));
        workspace.update_in(cx, |w, window, cx| w.close_tab(w.active, window, cx));
        cx.run_until_parked();
        assert_eq!(workspace.read_with(cx, |w, _| (w.tabs.len(), w.tab().path.clone())), (1, None));
        // It's gone when you close it. What you do meanwhile isn't disturbed.
        open(cx);
        workspace.update_in(cx, |w, window, cx| {
            w.new_file();
            w.typed("other");
            std::fs::remove_file(&file).unwrap();
            w.close_tab(0, window, cx);
            assert_eq!(w.tabs.len(), 1);
            // If you quit before that's known, it comes back too.
            let kept = w.current_session().0.tabs.into_iter().find(|tab| tab.path.as_ref() == Some(&file)).unwrap();
            assert_eq!(kept.unsaved.unwrap().to_string(), "mine");
            w.run(&Run(Command::Goto), window, cx);
        });
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            assert!(w.goto.take().is_some());
            assert_eq!((w.text(), w.tabs.len(), w.tabs[1].text(), w.tabs[1].document.is_modified()), ("other".into(), 2, "mine".into(), true));
            assert!(w.message().starts_with("a.txt was deleted"), "{}", w.message());
            w.save(1, window, cx);
        });
        cx.run_until_parked();
        assert!(!cx.has_pending_prompt());
        assert_eq!(std::fs::read_to_string(&file).unwrap(), "mine");
        // It's gone when you come back to the window.
        std::fs::remove_file(&file).unwrap();
        workspace.update(cx, |w, cx| w.look_for_gone_files(cx));
        cx.run_until_parked();
        assert!(workspace.read_with(cx, |w, _| w.tabs[1].is_unsaved()));
        // Unless it's put back.
        std::fs::write(&file, "mine").unwrap();
        workspace.update(cx, |w, cx| w.look_for_gone_files(cx));
        cx.run_until_parked();
        assert!(!workspace.read_with(cx, |w, _| w.tabs[1].is_unsaved()));
        std::fs::remove_file(&file).unwrap();
        workspace.update(cx, |w, cx| w.look_for_gone_files(cx));
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| w.save(1, window, cx));
        cx.run_until_parked();
        assert!(!cx.has_pending_prompt() && !workspace.read_with(cx, |w, _| w.tabs[1].is_unsaved()));
        // Or if you never left it, and quit then.
        workspace.update_in(cx, |w, window, cx| w.restore(&folder.join("session"), vec![], window, cx));
        cx.run_until_parked();
        std::fs::remove_file(&file).unwrap();
        assert!(workspace.read_with(cx, |w, _| w.closed.is_empty()));
        cx.executor().advance_clock(Duration::from_millis(800));
        cx.run_until_parked();
        let kept = workspace.update(cx, |w, _| w.current_session().0.tabs.iter().find(|tab| tab.path.as_ref() == Some(&file)).unwrap().unsaved.clone());
        assert_eq!(kept.unwrap().to_string(), "mine");
        // Also if its folder has become a file.
        std::fs::write(folder.join("b"), "").unwrap();
        assert!(is_gone(&folder.join("b/a.txt")) && !is_gone(&folder.join("b")) && is_gone(&folder));
        // Undoing what you've typed since doesn't make it look saved.
        workspace.update_in(cx, |w, window, cx| {
            // Written by the test, so saving would ask.
            std::fs::write(&file, "mine").unwrap();
            let index = w.tabs.iter().position(|tab| tab.path.as_ref() == Some(&file)).unwrap();
            w.tabs[index].gone = false;
            w.close_tab(index, window, cx);
        });
        cx.run_until_parked();
        open(cx);
        workspace.update_in(cx, |w, window, cx| {
            w.activate(w.tabs.iter().position(|tab| tab.path.as_ref() == Some(&file)).unwrap(), cx);
            w.save(w.active, window, cx);
        });
        cx.run_until_parked();
        workspace.update(cx, |w, _| w.typed("more"));
        std::fs::remove_file(&file).unwrap();
        workspace.update(cx, |w, cx| w.look_for_gone_files(cx));
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            w.run(&Run(Command::Undo), window, cx);
            assert_eq!((w.text(), w.is_modified()), ("mine".into(), true));
            // Nor is it lost if you open it again before it's back, or can't keep the session.
            let path = file.clone();
            w.closed.push((99, SavedTab { path: Some(path.clone()), disk: None, unsaved: Some(Document::new("first").snapshot()), selections: vec![], scroll: (0., 0.) }));
            w.bring_back_if_gone(99, path, cx);
            w.session = None;
            w.tabs.iter_mut().for_each(|tab| { tab.gone = false; let state = tab.document.begin_save(); tab.document.mark_saved(state) });
            assert!(!w.may_close(window, cx));
        });
        cx.simulate_prompt_answer("Go Back");
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert!(w.tabs.iter().any(|tab| tab.path.is_none() && tab.text() == "first" && tab.document.is_modified())));
        std::fs::remove_dir_all(folder).unwrap();
    }

    #[gpui::test]
    fn formatting_follows_the_settings_of_the_files_folder(cx: &mut TestAppContext) {
        let folder = std::env::temp_dir().join(format!("editor-quotes-{}", std::process::id()));
        let [single, double] = ["single", "double"].map(|quotes| {
            std::fs::create_dir_all(folder.join(quotes)).unwrap();
            std::fs::write(folder.join(quotes).join("ruff.toml"), format!("format.quote-style = \"{quotes}\"\n")).unwrap();
            folder.join(quotes).join("a.py")
        });
        let (workspace, cx) = with(cx, "x = ''");
        cx.executor().allow_parking();
        for again in [false, true] {
            workspace.update_in(cx, |w, window, cx| {
                w.tab_mut().document = Document::new(if again { "x = ''" } else { "x = \"\"" });
                w.tab_mut().path = Some(single.clone());
                w.format(window, cx);
                // As if you had saved it under another name while that runs.
                w.tab_mut().path = Some(double.clone());
                if again { w.format(window, cx); }
            });
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| assert_eq!(w.text(), if again { "x = \"\"\n" } else { "x = \"\"" }, "{}", w.message()));
        }
        // Nor does it matter any more that it couldn't format the old one.
        for moved in [false, true] {
            workspace.update_in(cx, |w, window, cx| {
                w.tab_mut().document = Document::new("x = (");
                w.tab_mut().path = Some(single.clone());
                w.message.clear();
                w.format(window, cx);
                if moved { w.tab_mut().path = Some(double.clone()); }
            });
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| assert_eq!(w.message().starts_with("Couldn't format"), !moved, "{}", w.message()));
        }
        std::fs::remove_dir_all(folder).unwrap();
    }

    #[test]
    fn a_formatter_that_hangs_is_stopped() {
        let start = std::time::Instant::now();
        // What it starts itself would keep its output open.
        let pids = std::env::temp_dir().join(format!("editor-hangs-{}", std::process::id()));
        let script = format!("sleep 60 & echo $$ $! > '{}'; wait", pids.display());
        let result = pipe(Path::new("/bin/sh"), &["-c", &script], Path::new("/tmp/a.py"), "x".into(), Duration::from_secs(2));
        assert_eq!(result, Err("sh didn't answer".into()));
        // Both are stopped.
        let running = std::fs::read_to_string(&pids).unwrap();
        assert_eq!(running.split_whitespace().count(), 2);
        let runs = |pid: &str| std::process::Command::new("kill").args(["-0", pid]).stderr(std::process::Stdio::null()).status().unwrap().success();
        while running.split_whitespace().any(runs) {
            assert!(start.elapsed() < Duration::from_secs(20), "{running} still runs");
            std::thread::sleep(Duration::from_millis(10));
        }
        std::fs::remove_file(pids).unwrap();
        // Nor does it matter if something that isn't stopped with it does that.
        let script = "import subprocess; subprocess.Popen(['sleep', '55'], start_new_session=True)";
        assert_eq!(pipe(Path::new("/usr/bin/python3"), &["-c", script], Path::new("/tmp/a.py"), "x".into(), Duration::from_secs(5)), Err("python3 didn't answer".into()));
        assert!(start.elapsed() < Duration::from_secs(50));
        assert_eq!(pipe(Path::new("/bin/sh"), &["-c", "cat"], Path::new("/tmp/a.py"), "x".into(), Duration::from_secs(60)), Ok("x".into()));
    }

    #[gpui::test]
    fn formatting_that_changes_nothing_leaves_the_cursor_alone(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "a long line\nx\na long line\n");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections(vec![Selection::cursor(9)]);
            w.run(&Run(Command::Down), window, cx);
            w.apply(w.active, vec![]);
            w.run(&Run(Command::Down), window, cx);
            assert_eq!((w.cursor().line, w.cursor().utf16), (2, 9));
        });
    }

    #[gpui::test]
    fn a_rename_never_touches_text_that_changed(cx: &mut TestAppContext) {
        let folder = std::env::temp_dir().join(format!("editor-rename-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let files = ["a.h", "b.h", "c.h", "d.h", "e.h", "f.h", "g.h", "h.h"].map(|name| folder.canonicalize().unwrap().join(name));
        std::fs::write(&files[0], "int data;\n").unwrap();
        std::fs::write(&files[1], "int f;\n").unwrap();
        std::fs::write(&files[2], "int ff;\n").unwrap();
        let (workspace, cx) = with(cx, "f();");
        cx.executor().allow_parking();
        let open = |file: &PathBuf, cx: &mut VisualTestContext| {
            workspace.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
            cx.run_until_parked();
        };
        // You type in this one while the drive is asked whether it changed.
        std::fs::write(&files[7], "int f;\n").unwrap();
        open(&files[7], cx);
        // The others change after you asked, and could mean another f now. One is closed, one is
        // opened after that, and one is still open with what was in it before.
        for file in &files[5..7] { std::fs::write(file, "int f;\n").unwrap(); open(file, cx); }
        std::thread::sleep(Duration::from_millis(5));
        let asked = SystemTime::now();
        std::thread::sleep(Duration::from_millis(5));
        for file in &files[3..5] { std::fs::write(file, "int f;\n").unwrap(); }
        // Your own save changes nothing.
        workspace.update_in(cx, |w, window, cx| w.save(w.active, window, cx));
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert!(w.tab().path.as_ref() == Some(&files[6]) && w.tab().disk != w.tab().read));
        open(&files[4], cx);
        std::fs::write(&files[5], "int  f;\n").unwrap();
        let edit = json!([{ "range": { "start": { "line": 0, "character": 4 }, "end": { "line": 0, "character": 5 } }, "newText": "g" }]);
        // Nor does anything change if you type while the drive is asked about the files.
        workspace.update_in(cx, |w, window, cx| {
            let changes: serde_json::Map<_, _> = files[6..].iter().map(|file| (format!("file://{}", file.display()), edit.clone())).collect();
            w.answered(Ask::Rename("f".into(), asked), json!({ "changes": changes }), window, cx);
            w.activate(w.tabs.iter().position(|tab| tab.path.as_ref() == Some(&files[7])).unwrap(), cx);
            w.typed(" ");
        });
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| {
            let texts = [6, 7].map(|file| w.tabs.iter().find(|tab| tab.path.as_ref() == Some(&files[file])).unwrap().text());
            assert_eq!((texts, w.message()), (["int f;\n".into(), " int f;\n".into()], CANCELLED.into()));
        });
        // One that doesn't fit is enough to change nothing. The others would no longer fit to it.
        for bad in [Some(0), Some(2), Some(3), Some(4), Some(5), None] {
            workspace.update_in(cx, |w, window, cx| {
                let its = [Some(1), Some(6), bad].into_iter().flatten().map(|index| &files[index]);
                let changes: serde_json::Map<_, _> = its.map(|file| (format!("file://{}", file.display()), edit.clone())).collect();
                w.answered(Ask::Rename("f".into(), asked), json!({ "changes": changes }), window, cx);
            });
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| {
                let text = |file: usize| w.tabs.iter().find(|tab| tab.path.as_ref() == Some(&files[file])).map(Tab::text);
                let Some(bad) = bad else { return assert_eq!([1, 6].map(text), ["int g;\n", "int g;\n"].map(|text| Some(text.into()))) };
                assert_eq!([1, 6].map(text), [None, Some("int f;\n".into())], "{bad}");
                assert!(w.message().ends_with(".h changed meanwhile, so nothing was renamed"), "{bad}: {}", w.message());
            });
        }
        let windows = Document::new("ab\r\ncd");
        assert_eq!([0, 2, 3, 4].map(|at| name_at(&windows, at)), [0..2, 0..2, 3..3, 4..6]);
        // Two ways to write é, which are one name in Python. The last é is part of another.
        for (name, text, after) in [("foo", "foo=1; foo;", None), ("col·leccio", "col·leccio=1;col·leccio", Some("x=1;x")), ("は\u{3099}", "は\u{3099}=1;ば", Some("x=1;x")), ("col", "col=1;col·leccio", None), ("caf\u{e9}", "caf\u{e9}=1;cafe\u{301}", Some("x=1;x")), ("cafe\u{301}", "caf\u{e9}=1;cafe\u{301}", Some("x=1;x")), ("\u{fb01}x", "fix=1;\u{fb01}x", Some("x=1;x")), ("cafe", "cafe=1;cafe\u{301}", None), ("caf\u{e9}", "caf\u{e9}=1;prix", None), ("x", "x=1;xx\u{302}", None)] {
            let second = text.find(';').unwrap() + 1;
            let part = |from: usize, to: usize| {
                let place = |at: usize| json!({ "line": 0, "character": text[..at].encode_utf16().count() });
                json!({ "range": { "start": place(from), "end": place(to) }, "newText": "x" })
            };
            // For the names that don't match, as if it had only found part of the second one.
            let end = if after.is_some() { text.len() } else { text.len().min(second + name.len()) };
            workspace.update(cx, |w, _| {
                w.tab_mut().document = Document::new(text);
                w.tab_mut().path = Some(files[0].with_extension(if name == "cafe\u{301}" { "PY" } else { "py" }));
                (w.tab_mut().disk, w.tab_mut().read) = (None, None);
                let edits = lsp::text_edits(&json!([part(0, second - 3), part(second, end)])).unwrap();
                w.rename_in(vec![(w.tab().path.clone().unwrap(), edits, None)], vec![], name, SystemTime::now());
                assert_eq!(w.text(), after.unwrap_or(text), "{name:?}");
                assert_eq!(name_at(&Document::new(text), text.chars().next().unwrap().len_utf8()), 0..second - 3);
            });
        }
    }

    #[gpui::test]
    fn composed_characters_go_to_every_cursor(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "a a a");
        workspace.update_in(cx, |w, window, cx| {
            let every = |w: &mut Workspace| w.tab_mut().document.set_selections([0, 2, 4].map(|at| Selection { anchor: at, head: at + 1 }).to_vec());
            // Option-E, then E.
            every(w);
            w.replace_and_mark_text_in_range(None, "´", None, window, cx);
            assert_eq!(w.text(), "´ ´ ´");
            w.replace_text_in_range(None, "é", window, cx);
            assert_eq!((w.text(), w.tab().document.selections().len()), ("é é é".into(), 3));
            // One undo takes back a letter that you held to choose an accent.
            let all = w.tab().document.selections().to_vec();
            w.tab_mut().document = Document::new("");
            w.typed("e");
            w.replace_text_in_range(Some(0..1), "é", window, cx);
            assert_eq!(w.text(), "é");
            w.run(&Run(Command::Undo), window, cx);
            assert_eq!(w.text(), "");
            w.run(&Run(Command::Redo), window, cx);
            assert_eq!(w.text(), "é");
            // But not one that was there before.
            w.replace_text_in_range(Some(0..1), "e", window, cx);
            w.run(&Run(Command::Undo), window, cx);
            assert_eq!(w.text(), "é");
            w.tab_mut().document = Document::new("é é é");
            w.tab_mut().document.set_selections(all);
            // Holding a key replaces what was just typed.
            w.typed("a");
            let (at, _) = { let (base, text) = w.input_context(); (to_utf16(&text, w.tab().document.selections()[0].head - base), text) };
            w.replace_text_in_range(Some(at - 1..at), "á", window, cx);
            assert_eq!(w.text(), "éá éá éá");
            // Typing in parts, as for Chinese, and changing your mind.
            w.replace_and_mark_text_in_range(None, "n", None, window, cx);
            w.replace_and_mark_text_in_range(None, "ni", None, window, cx);
            w.replace_and_mark_text_in_range(None, "你", None, window, cx);
            assert_eq!(w.text(), "éá你 éá你 éá你");
            w.replace_and_mark_text_in_range(None, "", None, window, cx);
            assert_eq!((w.text(), w.marked.clone(), w.tab().document.selections().len()), ("éá éá éá".into(), None, 3));
        });
    }

    #[gpui::test]
    fn composing_is_one_undo_step(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| {
            let undo = |w: &mut Workspace, window: &mut Window, cx: &mut Context<Workspace>| {
                w.run(&Run(Command::Undo), window, cx);
                w.text()
            };
            for letter in ["c", "a", "f"] { w.replace_text_in_range(None, letter, window, cx); }
            w.replace_and_mark_text_in_range(None, "´", None, window, cx);
            w.replace_text_in_range(None, "é", window, cx);
            w.replace_text_in_range(None, "s", window, cx);
            assert_eq!(w.text(), "cafés");
            assert_eq!([undo(w, window, cx), undo(w, window, cx)], ["caf", ""]);
            for _ in 0..2 { w.run(&Run(Command::Redo), window, cx); }
            assert_eq!(w.text(), "cafés");
            // In parts, over a selection, at two cursors.
            w.tab_mut().document = Document::new("ab ab");
            w.tab_mut().document.set_selections([0, 3].map(|at| Selection { anchor: at, head: at + 2 }).to_vec());
            for part in ["n", "ni", "ni h", "ni hao"] { w.replace_and_mark_text_in_range(None, part, None, window, cx); }
            w.replace_text_in_range(None, "你好", window, cx);
            assert_eq!(w.text(), "你好 你好");
            assert_eq!(undo(w, window, cx), "ab ab");
            assert_eq!(w.selected(), ["ab", "ab"]);
            // The next one is a step of its own, also if the first is left as it is.
            w.tab_mut().document = Document::new("");
            for part in ["n", "ni"] { w.replace_and_mark_text_in_range(None, part, None, window, cx); }
            w.unmark_text(window, cx);
            w.replace_and_mark_text_in_range(None, "h", None, window, cx);
            w.replace_text_in_range(None, "好", window, cx);
            assert_eq!([undo(w, window, cx), undo(w, window, cx)], ["ni", ""]);
            // And so is what's typed somewhere else after leaving one unfinished.
            w.replace_and_mark_text_in_range(None, "´", None, window, cx);
            w.mouse_down(0, 1, false, false, cx);
            w.replace_text_in_range(None, "x", window, cx);
            assert_eq!([undo(w, window, cx), undo(w, window, cx)], ["´", ""]);
            // The boxes have their own.
            w.run(&Run(Command::Find), window, cx);
            w.replace_and_mark_text_in_range(None, "´", None, window, cx);
            w.replace_text_in_range(None, "é", window, cx);
            assert_eq!(w.find.options.query, "é");
            w.run(&Run(Command::Undo), window, cx);
            assert_eq!(w.find.options.query, "");
        });
    }

    #[gpui::test]
    fn a_composed_backtick_is_only_typed(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "x = 1\n");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().path = Some("/a.py".into());
            w.replace_and_mark_text_in_range(None, "`", None, window, cx);
            w.replace_text_in_range(None, "`", window, cx);
            assert_eq!((w.text(), w.selected(), w.tests.open), ("`x = 1\n".into(), vec![String::new()], false));
            w.replace_text_in_range(Some(0..1), "`", window, cx);
            assert_eq!((w.text(), w.tests.open), ("`x = 1\n".into(), false));
            // By itself, it still shows them.
            w.replace_text_in_range(None, "`", window, cx);
            assert_eq!((w.text(), w.tests.open), ("`x = 1\n".into(), true));
        });
    }

    #[gpui::test]
    fn a_late_shortcut_never_replaces_newer_settings(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "");
        let file = std::env::temp_dir().join(format!("editor-late-{}", std::process::id()));
        std::fs::write(&file, "").unwrap();
        let saved = |keys: &str| Ok((format!("[{{ \"keys\": \"{keys}\", \"command\": \"edit.undo\" }}]"), files::stamp(&file).unwrap()));
        workspace.update(cx, |w, cx| {
            w.shortcut_saved(&file, saved("f8"), w.config_version, cx);
            assert!(!w.config_outdated);
            let started = w.config_version;
            // Meanwhile, something else was applied.
            w.shortcut_saved(&file, saved("f9"), w.config_version, cx);
            w.shortcut_saved(&file, saved("f7"), started, cx);
            assert!(w.config_outdated);
        });
        let undo = |cx: &mut VisualTestContext, keys: &str| cx.update(|_, cx| {
            let keys = gpui::Keystroke::parse(String::leak(keys.to_string())).unwrap();
            cx.key_bindings().borrow().all_bindings_for_input(&[keys]).iter().any(|binding| binding.action().partial_eq(&Run(Command::Undo)))
        });
        assert_eq!(["f7", "f8", "f9"].map(|keys| undo(cx, keys)), [false, false, true]);
        std::fs::remove_file(file).unwrap();
    }

    /// What you typed in full is meant, even if the server puts something else first.
    #[gpui::test]
    fn enter_never_changes_a_name_you_typed_in_full(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().path = Some("a.py".into());
            for (offered, typed, expected) in [
                (&["Node", "node"][..], "node", "node\n"),
                (&["Counter", "counter", "counters"], "counter", "counter\n"),
                (&["NodeList", "nodes", "node_count"], "node", "node_count"),
                (&["False"], "false", "false\n"),
                (&["False", "false_count"], "false", "false\n"),
                // Only has the same letters somewhere, so it's not what you've begun to type.
                (&["bad_optional_access"], "optional", "optional\n"),
            ] {
                w.tab_mut().document = Document::new("");
                w.typed(typed);
                let items: Vec<_> = offered.iter().map(|label| json!({ "label": label })).collect();
                w.answered(Ask::Completion, json!(items), window, cx);
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.text(), expected, "{typed} from {offered:?}");
            }
            // Nor a word of C++, which clangd doesn't list.
            w.tab_mut().path = Some("a.cpp".into());
            for (typed, offered, expected) in [("false", "false_value", "false\n"), ("else", "else_part", "else\n"), ("fals", "false_value", "false_value")] {
                w.tab_mut().document = Document::new("");
                w.typed(typed);
                w.answered(Ask::Completion, json!([{ "label": offered }]), window, cx);
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.text(), expected);
            }
            w.tab_mut().path = Some("a.py".into());
            // In the middle of a word, its end isn't there twice. But what comes after can be another.
            for (rest, typed, offered, expected) in [("end(1)", "app", "append", "append(1)"), ("items", "le", "len", "lenitems"), ("", "app", "append", "append")] {
                w.tab_mut().document = Document::new(rest);
                w.typed(typed);
                w.answered(Ask::Completion, json!([{ "label": offered }]), window, cx);
                w.accept_completion();
                assert_eq!(w.text(), expected);
            }
            // Also if you've deleted some of it since, and the server hasn't answered to that yet.
            for (offered, expected) in [(None, "count\n"), (Some(["count", "count_total"]), "count\n"), (Some(["count_total", "count_up"]), "count_total")] {
                w.tab_mut().document = Document::new("");
                w.typed("count_t");
                w.answered(Ask::Completion, json!([{ "label": "count_total" }]), window, cx);
                for _ in 0..2 { w.run(&Run(Command::DeleteLeft), window, cx); }
                assert!(w.popup.is_some());
                if let Some(offered) = offered { w.answered(Ask::Completion, json!(offered.map(|label| json!({ "label": label }))), window, cx); }
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.text(), expected, "{offered:?}");
            }
            // If you've asked for the list, Enter takes what's selected.
            for (before, after) in [("", ""), ("", "a"), ("a", ""), ("a", "r")] {
                w.tab_mut().document = Document::new("");
                w.typed("fb");
                w.run(&Run(Command::Complete), window, cx);
                // Typing on brings a new answer, but it's still the list you've asked for.
                for more in [before, after] {
                    if !more.is_empty() { w.typed(more); }
                    w.answered(Ask::Completion, json!([{ "label": "foo_bar" }]), window, cx);
                }
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.text(), "foo_bar", "{before} {after}");
            }
            // The same with what you've picked, however the list changes meanwhile.
            for refreshed in [false, true] {
                w.tab_mut().document = Document::new("");
                w.typed("f");
                w.answered(Ask::Completion, json!([{ "label": "fab" }, { "label": "foo_bar" }]), window, cx);
                w.run(&Run(Command::Down), window, cx);
                w.typed("b");
                if refreshed { w.answered(Ask::Completion, json!([{ "label": "fab" }, { "label": "fb_a" }, { "label": "foo_bar" }]), window, cx); }
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.text(), "foo_bar", "{refreshed}");
            }
            // It ends with the word, with Escape, and when nothing is left of it.
            for (keys, text) in [
                (&[" ", "fb"][..], "fb fb\n"),
                (&["escape", "a"], "fba\n"),
                (&["delete", "delete", "fb"], "fb\n"),
                (&["take", "select", "fb"], "fb\n"),
                (&["select", "fb"], "fb\n"),
            ] {
                for answered in [true, false] {
                    w.tab_mut().document = Document::new("");
                    w.typed("fb");
                    w.run(&Run(Command::Complete), window, cx);
                    if answered { w.answered(Ask::Completion, json!([{ "label": "foo_bar" }]), window, cx); }
                    for key in keys {
                        match *key {
                            "escape" => w.run(&Run(Command::Cancel), window, cx),
                            "delete" => w.run(&Run(Command::DeleteLeft), window, cx),
                            "take" => w.run(&Run(Command::Indent), window, cx),
                            "select" => w.run(&Run(Command::SelectAll), window, cx),
                            text => w.typed(text),
                        }
                    }
                    w.answered(Ask::Completion, json!([{ "label": "foo_bar" }]), window, cx);
                    w.run(&Run(Command::Newline), window, cx);
                    assert_eq!(w.text(), text, "{keys:?} {answered}");
                }
            }
            // Two can only differ in what they import.
            let from = |module: &str, end: usize| {
                let at = |c: usize| json!({ "line": 1, "character": c });
                let import = json!([{ "range": { "start": { "line": 0, "character": 0 }, "end": { "line": 0, "character": 0 } }, "newText": format!("from {module} import Pattern\n") }]);
                json!({ "label": "Pattern", "additionalTextEdits": import, "textEdit": { "range": { "start": at(0), "end": at(end) }, "newText": "Pattern" } })
            };
            w.tab_mut().document = Document::new("\n");
            w.tab_mut().document.set_selections(vec![Selection::cursor(1)]);
            w.typed("Pa");
            w.answered(Ask::Completion, json!([from("re", 2), from("typing", 2)]), window, cx);
            w.run(&Run(Command::Down), window, cx);
            w.typed("t");
            w.answered(Ask::Completion, json!([from("re", 3), from("typing", 3)]), window, cx);
            w.run(&Run(Command::Newline), window, cx);
            assert_eq!(w.text(), "from typing import Pattern\n\nPattern");
            // The next one that opens by itself isn't.
            w.tab_mut().document = Document::new("");
            w.typed("fb");
            w.answered(Ask::Completion, json!([{ "label": "foo_bar" }]), window, cx);
            w.run(&Run(Command::Newline), window, cx);
            assert_eq!(w.text(), "fb\n");
            // Pyright offers what fits in a string with its quotes, and replaces them too.
            for (typed, expected) in [("fo", "f(\"foobar\")"), ("fb", "f(\"fb\n\")"), ("foobar", "f(\"foobar\n\")"), ("Foobar", "f(\"Foobar\n\")")] {
                w.tab_mut().document = Document::new("f(\"\")");
                w.tab_mut().document.set_selections(vec![Selection::cursor(3)]);
                w.typed(typed);
                let range = json!({ "start": { "line": 0, "character": 2 }, "end": { "line": 0, "character": 4 + typed.len() } });
                w.answered(Ask::Completion, json!([{ "label": "\"foobar\"", "textEdit": { "range": range, "newText": "\"foobar\"" } }]), window, cx);
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.text().replace("    ", ""), expected);
            }
            // They're still on the list, for the arrow keys and Tab.
            for (offered, typed) in [("bad_optional_access", "optional"), ("False", "false")] {
                w.tab_mut().document = Document::new("");
                w.typed(typed);
                w.answered(Ask::Completion, json!([{ "label": offered }]), window, cx);
                w.run(&Run(Command::Indent), window, cx);
                assert_eq!(w.text(), offered);
            }
        });
    }

    #[gpui::test]
    fn completion_for_an_old_cursor_is_dropped(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "fo fo");
        workspace.update_in(cx, |w, window, cx| {
            let key: ServerKey = ("C++", PathBuf::from("/"));
            w.servers.insert(key.clone(), Server::new(9, None));
            let cursor = Position { line: 0, utf16: 2 };
            w.pending.insert((9, 1), Pending { ask: Ask::Completion, tab: w.tab().id, edits: w.edits, acts: w.acts, cursor });
            w.tab_mut().document.set_selections(vec![Selection::cursor(5)]);
            w.server_event(key, 9, Event::Response { id: 1, result: Ok(list([0, 2], "foo")) }, window, cx);
            assert!(w.popup.is_none());
        });
    }

    /// The answer can still be on its way when you press Escape or do something else.
    #[gpui::test]
    fn completion_that_you_ended_doesnt_come_back(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "pri");
        workspace.update_in(cx, |w, window, cx| {
            let key: ServerKey = ("Python", PathBuf::from("/"));
            w.servers.insert(key.clone(), Server::new(9, None));
            for (id, end) in [None, Some(Command::Cancel), Some(Command::SelectAll)].into_iter().enumerate() {
                w.tab_mut().document.set_selections(vec![Selection::cursor(3)]);
                let pending = Pending { ask: Ask::Completion, tab: w.tab().id, edits: w.edits, acts: w.acts, cursor: w.cursor() };
                w.pending.insert((9, id as u64), pending);
                if let Some(command) = end { w.run(&Run(command), window, cx); }
                w.server_event(key.clone(), 9, Event::Response { id: id as u64, result: Ok(json!([{ "label": "print" }])) }, window, cx);
                assert_eq!(w.popup.is_some(), end.is_none(), "{end:?}");
            }
        });
    }

    #[gpui::test]
    fn completion_applies_its_other_changes_after_more_typing(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "top\nf\nend");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections(vec![Selection::cursor(5)]);
            let at = |line: u32| json!({ "start": { "line": line, "character": 0 }, "end": { "line": line, "character": 0 } });
            let items = json!([{ "label": "food", "additionalTextEdits": [
                { "range": at(0), "newText": "import\n" }, { "range": at(2), "newText": "declare\n" }] }]);
            w.answered(Ask::Completion, items, window, cx);
            w.typed("o");
            w.accept_completion();
            assert_eq!(w.text(), "import\ntop\nfood\ndeclare\nend");
            assert_eq!(w.cursor(), Position { line: 2, utf16: 4 });
        });
    }

    /// What's after the cursor isn't where the list says any more.
    #[gpui::test]
    fn replacing_a_selection_closes_the_completion_list(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| {
            for after in ["", "\nnext line"] {
                w.tab_mut().document = Document::new(&format!("prXYZ{after}"));
                w.tab_mut().document.set_selections(vec![Selection { anchor: 5, head: 2 }]);
                let end = json!({ "line": 0, "character": 5 });
                let items = json!([{ "label": "print", "additionalTextEdits": [{ "range": { "start": end, "end": end }, "newText": "\n#" }] }]);
                w.answered(Ask::Completion, items, window, cx);
                assert!(w.popup.is_some());
                w.typed("i");
                w.accept_completion();
                assert_eq!(w.text(), format!("pri{after}"));
            }
            // In both directions, by a character of several bytes, and after deleting what was selected.
            for (anchor, head) in [(9, 13), (13, 9)] {
                for (text, delete) in [("ν", false), ("ç", false), ("v", false), ("ν", true)] {
                    w.tab_mut().document = Document::new("return   +val;");
                    w.tab_mut().document.set_selections(vec![Selection { anchor, head }]);
                    w.answered(Ask::Completion, list([10, 13], "value"), window, cx);
                    assert_eq!(w.popup.is_some(), head == 13);
                    if delete { w.run(&Run(Command::DeleteLeft), window, cx); }
                    w.typed(text);
                    assert!(w.popup.is_none());
                    assert_eq!(w.text(), format!("return   {text};"));
                }
            }
            // It still fits if only the word itself was selected.
            w.tab_mut().document = Document::new("+val;");
            w.tab_mut().document.set_selections(vec![Selection { anchor: 1, head: 4 }]);
            w.answered(Ask::Completion, list([1, 4], "value"), window, cx);
            w.typed("v");
            w.accept_completion();
            assert_eq!(w.text(), "+value;");
        });
    }

    #[gpui::test]
    fn other_edits_close_the_completion_list(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "x=1;fo");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections(vec![Selection::cursor(6)]);
            w.answered(Ask::Completion, list([4, 6], "food"), window, cx);
            assert!(w.popup.is_some());
            let at = Position { line: 0, utf16: 1 };
            w.apply(w.active, vec![TextEdit { range: at..at, text: " ".into() }]);
            assert!(w.popup.is_none());
        });
    }

    #[gpui::test]
    fn a_rename_is_dropped_if_a_tab_closed_meanwhile(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "int foo;");
        workspace.update_in(cx, |w, window, cx| {
            let key: ServerKey = ("C++", PathBuf::from("/"));
            w.servers.insert(key.clone(), Server::new(9, None));
            let pending = Pending { ask: Ask::Rename("foo".into(), SystemTime::now()), tab: w.tab().id, edits: w.edits, acts: w.acts, cursor: w.cursor() };
            w.pending.insert((9, 1), pending);
            w.remove_tab(w.tabs[0].id, cx);
            w.server_event(key, 9, Event::Response { id: 1, result: Ok(json!({})) }, window, cx);
            assert!(w.message().starts_with("Cancelled"), "{}", w.message());
        });
    }

    #[gpui::test]
    fn the_end_of_a_very_long_line_can_be_seen(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, &format!("{}\nshort", "word ".repeat(20_000)));
        for command in [Command::LineEnd, Command::Left, Command::LineStart] {
            workspace.update_in(cx, |w, window, cx| w.run(&Run(command), window, cx));
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| {
                let x = w.caret.x - w.bounds.left();
                assert!(x > gpui::px(0.) && x < w.bounds.size.width, "{command:?} drew the cursor at {x:?}");
                assert_eq!(w.tab().scroll.0 > 0., command != Command::LineStart);
            });
        }
    }

    #[gpui::test]
    fn the_tab_in_front_and_settings_stay_in_view(cx: &mut TestAppContext) {
        use gpui::px;
        let (workspace, cx) = with(cx, "");
        let width = cx.update(|window, _| f32::from(window.viewport_size().width));
        let check = |workspace: &gpui::Entity<Workspace>, index: usize, cx: &mut VisualTestContext| {
            workspace.update_in(cx, |w, _, cx| w.activate(index, cx));
            cx.run_until_parked();
            let strip = workspace.read_with(cx, |w, _| w.tab_strip.0.clone());
            let (tab, all, moved) = (strip.bounds_for_item(index).unwrap(), strip.bounds(), strip.offset().x);
            assert!(tab.left() + moved >= all.left() && tab.right() + moved <= all.right() + px(0.1), "{index}: {tab:?} {all:?} {moved:?}");
            assert!(f32::from(all.right()) < width - 150.);
            // The button at the end is still there.
            cx.simulate_click(gpui::point(px(width - 30.), px(18.)), Default::default());
            workspace.update(cx, |w, _| {
                assert!(w.front == Some(Page::Settings), "{index}");
                w.close_settings();
            });
        };
        for number in 0..20 {
            workspace.update(cx, |w, cx| {
                w.add_tab(Some(format!("/tmp/none/best_time_to_buy_and_sell_stock_{number}.txt").into()), Document::new(""), None);
                cx.notify();
            });
            let last = workspace.read_with(cx, |w, _| w.tabs.len() - 1);
            check(&workspace, last, cx);
        }
        for index in [0, 10, 19] { check(&workspace, index, cx); }
    }

    #[gpui::test]
    fn scrolling_sideways_only_as_far_as_the_text_goes(cx: &mut TestAppContext) {
        use gpui::px;
        let (workspace, cx) = with(cx, &"short\n".repeat(200));
        let scroll = |x: f32, y: f32, phase: gpui::TouchPhase, cx: &mut VisualTestContext| {
            cx.simulate_event(gpui::ScrollEvent {
                position: gpui::point(px(300.), px(200.)),
                delta: gpui::ScrollDelta::Pixels(gpui::point(px(x), px(y))),
                touch_phase: phase,
                ..Default::default()
            });
            workspace.read_with(cx, |w, _| w.tab().scroll)
        };
        use gpui::TouchPhase::{Moved, Started};
        // Down, not perfectly straight, and then sideways, where there's nothing.
        scroll(-3., -30., Started, cx);
        for _ in 0..10 { scroll(-3., -30., Moved, cx); }
        assert_eq!(workspace.read_with(cx, |w, _| w.tab().scroll), (0., 330.));
        assert_eq!(scroll(-50., -1., Started, cx), (0., 330.));
        // Up to the end of a long line.
        workspace.update_in(cx, |w, _, cx| {
            w.tab_mut().document.insert(&"x".repeat(1000));
            cx.notify();
        });
        for _ in 0..200 { scroll(-100., 0., Moved, cx); }
        let (x, _) = scroll(-100., 0., Moved, cx);
        assert!(x > 1000. && x == scroll(-100., 0., Moved, cx).0, "{x}");
        assert_eq!(scroll(100000., 0., Moved, cx).0, 0.);
    }

    #[gpui::test]
    fn going_somewhere_takes_the_keyboard_there(cx: &mut TestAppContext) {
        let folder = std::env::temp_dir().join(format!("editor-somewhere-{}", std::process::id()));
        std::fs::create_dir_all(&folder).unwrap();
        let other = folder.join("other.txt");
        std::fs::write(&other, "other\n").unwrap();
        for go in 0..3 {
            let (workspace, cx) = with(cx, "one\ntwo\nthree\n");
            workspace.update_in(cx, |w, window, cx| {
                w.run(&Run(Command::Find), window, cx);
                w.typed("one");
                match go {
                    0 => w.run(&Run(Command::New), window, cx),
                    1 => w.open(other.clone(), window, cx),
                    _ => {
                        w.run(&Run(Command::GotoLine), window, cx);
                        w.typed("3");
                        w.run(&Run(Command::Newline), window, cx);
                    }
                }
            });
            cx.run_until_parked();
            workspace.update_in(cx, |w, _, _| {
                w.typed("X");
                assert!(w.text().contains('X') && w.find.open, "{go}: {:?}", w.text());
            });
        }
    }

    #[gpui::test]
    fn the_panel_never_covers_your_line(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, &"x\n".repeat(300));
        let shown = |cx: &mut VisualTestContext| {
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| {
                let (row, height) = (look().line_height as f64, f32::from(w.bounds.size.height) as f64);
                (((w.cursor().line as f64 + 1.) * row - w.tab().scroll.1 <= height), w.tab().scroll.1)
            })
        };
        let press = |command: Command, cx: &mut VisualTestContext| {
            workspace.update_in(cx, |w, window, cx| {
                w.run(&Run(command), window, cx);
                cx.notify();
            });
        };
        workspace.update(cx, |_, cx| cx.notify());
        shown(cx);
        // On the last line that's in view.
        workspace.update(cx, |w, _| {
            let last = (f32::from(w.bounds.size.height) / look().line_height) as usize - 1;
            w.put_cursor(w.active, Position { line: last, utf16: 0 }, None);
        });
        assert_eq!(shown(cx), (true, 0.));
        press(Command::ToggleTests, cx);
        let after = shown(cx);
        assert!(after.0 && after.1 > 0., "{after:?} {:?}", workspace.read_with(cx, |w, _| (w.bounds, w.cursor(), w.tests.open)));
        press(Command::ToggleTests, cx);
        // But it doesn't take you back from where you're reading.
        workspace.update(cx, |w, cx| {
            w.tab_mut().scroll.1 = 200. * look().line_height as f64;
            cx.notify();
        });
        shown(cx);
        press(Command::ToggleTests, cx);
        assert_eq!(shown(cx).1, 200. * look().line_height as f64);
    }

    #[gpui::test]
    fn tab_indents_a_whole_line(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "one = 1\ntwo three\n");
        workspace.update_in(cx, |w, window, cx| {
            w.mouse_down(2, 3, false, false, cx);
            w.run(&Run(Command::Indent), window, cx);
            assert_eq!(w.text(), "    one = 1\ntwo three\n");
            w.run(&Run(Command::Indent), window, cx);
            assert_eq!(w.text(), "        one = 1\ntwo three\n");
            // A part of it is replaced.
            w.mouse_down(17, 2, false, false, cx);
            w.run(&Run(Command::Indent), window, cx);
            assert_eq!(w.text(), "        one = 1\n     three\n");
            // Also with another cursor.
            w.mouse_down(10, 3, false, false, cx);
            w.mouse_down(21, 1, true, false, cx);
            w.run(&Run(Command::Indent), window, cx);
            assert_eq!(w.text(), "            one = 1\n        three\n");
            w.tab_mut().document = Document::new("one\nx\n");
            w.mouse_down(1, 3, false, false, cx);
            w.mouse_down(5, 1, true, false, cx);
            w.run(&Run(Command::Indent), window, cx);
            assert_eq!(w.text(), "    one\nx   \n");
        });
    }

    #[gpui::test]
    fn closing_find_cancels_its_jump(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "one two");
        workspace.update_in(cx, |w, window, cx| {
            w.run(&Run(Command::Find), window, cx);
            w.typed("two");
            w.update_background(cx);
            w.run(&Run(Command::Cancel), window, cx);
        });
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!(w.selected(), [""]));
    }

    #[gpui::test]
    fn finding_all_late_changes_only_what_you_searched(cx: &mut TestAppContext) {
        // Typing in the box goes on there, and nothing is selected any more.
        for composing in [true, false] {
            let (workspace, cx) = with(cx, "🙂 foo");
            workspace.update_in(cx, |w, window, cx| {
                w.run(&Run(Command::FindReplace), window, cx);
                w.typed("foo");
                w.run(&Run(Command::Indent), window, cx);
                w.run(&Run(Command::FindAll), window, cx);
                // The search isn't done yet.
                if composing { w.replace_and_mark_text_in_range(None, "ni", None, window, cx) } else { w.replace_text_in_range(None, "ni", window, cx) }
            });
            cx.run_until_parked();
            workspace.update_in(cx, |w, window, cx| {
                assert_eq!((w.find.focus, w.selected(), w.match_count()), (Some(1), vec![String::new()], 1));
                if composing { w.replace_and_mark_text_in_range(None, "nih", None, window, cx) }
                w.replace_text_in_range(None, if composing { "你" } else { "h" }, window, cx);
                let box_text = w.find.boxes[1].slice(0..w.find.boxes[1].len());
                assert_eq!((w.text(), box_text.as_str()), ("🙂 foo".into(), if composing { "你" } else { "nih" }));
                // While something is composed and the search is done, it's left as it is.
                w.replace_and_mark_text_in_range(None, "´", None, window, cx);
                w.run(&Run(Command::FindAll), window, cx);
                assert_eq!((w.find.focus, w.selected()), (None, vec!["foo".to_string()]));
                w.replace_and_mark_text_in_range(None, "n", None, window, cx);
                assert_eq!(w.text(), "🙂 n");
            });
        }
        // A file that opens takes the place of the empty tab.
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        workspace.update_in(cx, |w, window, cx| {
            w.run(&Run(Command::Find), window, cx);
            w.typed("foo");
            w.run(&Run(Command::FindAll), window, cx);
            let tab = w.new_tab(Some("/a.txt".into()), Document::new("a foo foo"), None);
            w.insert_tab(tab);
            assert_eq!(w.tabs.len(), 1);
        });
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!((w.selected(), w.match_count()), (vec![String::new()], 2)));
        for close in [false, true] {
            let (workspace, cx) = with(cx, "foo foo");
            workspace.update_in(cx, |w, window, cx| {
                w.add_tab(None, Document::new("a foo foo"), None);
                w.run(&Run(Command::Find), window, cx);
                w.typed("foo");
                w.run(&Run(Command::FindAll), window, cx);
                // With the mouse, so it's no command.
                if close { w.remove_tab(w.tab().id, cx) } else { w.activate(1, cx) }
            });
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| assert_eq!((w.selected(), w.match_count()), (vec![String::new()], 2), "{close}"));
        }
    }

    #[gpui::test]
    fn a_click_drops_finding_all(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "foo foo");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().wanted = true;
            w.add_tab(None, Document::new("a foo foo"), None);
            w.run(&Run(Command::FindReplace), window, cx);
        });
        cx.run_until_parked();
        let find = workspace.read_with(cx, |w, _| w.box_caret);
        workspace.update_in(cx, |w, window, cx| w.run(&Run(Command::Indent), window, cx));
        cx.run_until_parked();
        let replace = workspace.read_with(cx, |w, _| w.box_caret);
        let click = |at: Point<Pixels>, cx: &mut VisualTestContext| cx.update(|window, cx| {
            let down = gpui::MouseDownEvent { button: gpui::MouseButton::Left, position: at, click_count: 1, ..Default::default() };
            window.dispatch_event(gpui::PlatformInput::MouseDown(down), cx);
        });
        // The other tab, and this one a little further on.
        let first = gpui::point(gpui::px(100.), gpui::px(10.));
        click(first, cx);
        let mut second = first;
        while workspace.read_with(cx, |w, _| w.active == 0) {
            second.x += gpui::px(10.);
            click(second, cx);
        }
        // Each of the boxes, and another tab before you come back.
        for (query, focus, clicks) in [("foo", 0, vec![find]), ("oo", 1, vec![replace]), ("fo", 1, vec![first, second])] {
            let clicks = clicks.into_iter().map(|at| at + gpui::point(gpui::px(2.), gpui::px(5.)));
            workspace.update_in(cx, |w, window, cx| {
                w.focus_find(0);
                w.find.boxes[0] = Document::new(query);
                w.query_changed();
                w.focus_find(if clicks.len() == 1 { 1 - focus } else { focus });
                w.run(&Run(Command::FindAll), window, cx);
                assert!(!w.matches_are_current());
            });
            for at in clicks { click(at, cx); }
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| assert_eq!((w.active, w.find.focus, w.tab().document.selections().len(), w.match_count()), (1, Some(focus), 1, 2), "{query}"));
        }
    }

    #[gpui::test]
    fn functions_are_found_in_the_background(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "def one(): pass\n");
        workspace.update(cx, |w, cx| {
            w.tab_mut().colours = colours(Some(Path::new("a.py")), &w.tab().document);
            cx.notify();
        });
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            w.run(&Run(Command::GotoSymbol), window, cx);
            assert_eq!(w.goto_rows(), [""; 0], "it doesn't wait for them");
        });
        cx.run_until_parked();
        // Typing only searches the ones it has.
        workspace.update_in(cx, |w, window, cx| {
            assert_eq!(w.goto_rows(), ["one"]);
            w.typed("x");
            assert_eq!(w.goto_rows(), [""; 0]);
            w.run(&Run(Command::DeleteLeft), window, cx);
            assert_eq!(w.goto_rows(), ["one"]);
            // The file changes while the box is open.
            w.tab_mut().document.edit(vec![Edit { range: 0..0, text: "class Two: pass\n".into() }]);
            w.changed(w.active);
            cx.notify();
        });
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!(w.goto_rows(), ["Two", "one"]));
        // Enter before they're there takes the one you typed, unless you've done something since.
        // If the box stays, it shows you the one it found.
        for (name, more, closes, at) in [("one", "", true, 20), ("on", "e", false, 20), ("three", "", false, 0)] {
            workspace.update_in(cx, |w, window, cx| {
                w.goto = None;
                w.tab_mut().document.set_selections(vec![Selection::cursor(0)]);
                w.run(&Run(Command::GotoSymbol), window, cx);
                w.typed(name);
                w.run(&Run(Command::Newline), window, cx);
                assert!(w.goto.is_some() && w.goto_rows().is_empty());
                if !more.is_empty() { w.typed(more) }
            });
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| {
                assert_eq!((w.goto.is_none(), w.tab().document.newest()), (closes, at), "{name}{more}");
            });
        }
    }

    #[gpui::test]
    fn a_wide_sign_is_part_of_a_name(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "one\ntwo\n");
        workspace.update_in(cx, |w, window, cx| {
            w.recent = ["＠notes.py", "＞cafe\u{301}.py", "：2.py"].map(|name| Path::new("/a").join(name)).to_vec();
            for (typed, found) in [("＠notes", "＠notes.py"), ("＞caf\u{e9}", "＞cafe\u{301}.py"), ("：2", "：2.py"), ("＠notes:2", "＠notes.py"), (":2", "Line 2")] {
                w.goto = None;
                w.run(&Run(Command::Goto), window, cx);
                w.typed(typed);
                assert_eq!(w.goto_rows(), [found], "{typed}");
            }
        });
    }

    #[gpui::test]
    fn the_newest_cursor_is_shown(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, &"line\n".repeat(400));
        let top = |cx: &mut VisualTestContext| {
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| (w.tab().scroll.1 / look().line_height as f64).round() as usize)
        };
        workspace.update_in(cx, |w, _, cx| {
            w.tab_mut().document.set_selections(vec![Selection::cursor(200 * 5)]);
            w.tab_mut().scroll.1 = 200. * look().line_height as f64;
            cx.notify();
        });
        assert_eq!(top(cx), 200);
        for line in (195..200).rev() {
            workspace.update_in(cx, |w, window, cx| w.run(&Run(Command::CursorAbove), window, cx));
            assert_eq!(top(cx), line);
        }
        // The next match can be back at the start of the file.
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections(vec![Selection { anchor: 399 * 5, head: 399 * 5 + 4 }]);
            w.tab_mut().reveal = true;
            cx.notify();
            let _ = window;
        });
        assert!(top(cx) > 300);
        workspace.update_in(cx, |w, window, cx| w.run(&Run(Command::SelectNext), window, cx));
        assert_eq!(top(cx), 0);
        // Afterwards, it's the last one again.
        workspace.update_in(cx, |w, window, cx| w.run(&Run(Command::Right), window, cx));
        assert!(top(cx) > 300);
    }

    #[gpui::test]
    fn tab_lines_up_every_cursor(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "a\nabc\né\n\nab");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections([1, 5, 8, 9].map(Selection::cursor).to_vec());
            w.run(&Run(Command::Indent), window, cx);
            assert_eq!(w.text(), "a   \nabc \né   \n    \nab");
            // Two in one line, and one that replaces something.
            w.tab_mut().document = Document::new("abc\nabcdef");
            w.tab_mut().document.set_selections(vec![Selection::cursor(5), Selection { anchor: 6, head: 8 }, Selection::cursor(9)]);
            w.run(&Run(Command::Indent), window, cx);
            assert_eq!(w.text(), "abc\na   b   e   f");
            // By what's drawn, where an accent has no place of its own and a tab has several.
            w.tab_mut().document = Document::new("aX\ne\u{301}X\nb\tX");
            w.tab_mut().document.set_selections([1, 6, 10].map(Selection::cursor).to_vec());
            w.run(&Run(Command::Indent), window, cx);
            assert_eq!(w.text(), "a   X\ne\u{301}   X\nb\t   X");
        });
    }

    #[gpui::test]
    fn clicks_in_a_box_stay_there(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, &"some text\n".repeat(50));
        let click = |cx: &mut VisualTestContext, at: Point<Pixels>| {
            cx.simulate_click(at, gpui::Modifiers::default());
            cx.run_until_parked();
        };
        let near = |at: Point<Pixels>| gpui::point(at.x - gpui::px(4.), at.y + gpui::px(5.));
        workspace.update_in(cx, |w, window, cx| {
            w.run(&Run(Command::GotoLine), window, cx);
            w.typed("7");
        });
        cx.run_until_parked();
        let at = near(workspace.read_with(cx, |w, _| w.box_caret));
        click(cx, at);
        workspace.read_with(cx, |w, _| assert_eq!((w.goto_rows(), w.cursor().line), (vec!["Line 7".to_string()], 6)));
        // A row that has changed since it was drawn isn't the one you clicked.
        workspace.update_in(cx, |w, _, _| w.typed("1"));
        click(cx, at + gpui::point(gpui::px(0.), gpui::px(30.)));
        workspace.read_with(cx, |w, _| assert_eq!(w.goto_rows(), ["Line 51"]));
        click(cx, at + gpui::point(gpui::px(0.), gpui::px(30.)));
        workspace.read_with(cx, |w, _| assert_eq!((w.goto.is_none(), w.cursor().line), (true, 50)));
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().document.set_selections(vec![Selection::cursor(0)]);
            w.run(&Run(Command::Cancel), window, cx);
            w.rename = Some((Document::new("text"), (w.cursor(), w.tab().document.version())));
            cx.notify();
        });
        cx.run_until_parked();
        let at = near(workspace.read_with(cx, |w, _| w.box_caret));
        click(cx, at + gpui::point(gpui::px(8.), gpui::px(0.)));
        workspace.read_with(cx, |w, _| assert!(w.rename.is_some() && w.cursor() == Position { line: 0, utf16: 0 }));
        // A click on a completion takes that one.
        workspace.update_in(cx, |w, window, cx| {
            w.rename = None;
            w.typed("s");
            w.answered(Ask::Completion, json!([{ "label": "sort" }, { "label": "sum" }]), window, cx);
            assert_eq!(w.completions(), ["sort", "sum"]);
            cx.notify();
        });
        cx.run_until_parked();
        let at = workspace.read_with(cx, |w, _| w.caret + gpui::point(gpui::px(30.), gpui::px(look().line_height * 2.5)));
        // Also if there's a newer list that isn't drawn yet, or that no longer has it.
        workspace.update_in(cx, |w, window, cx| {
            let drawn = w.popup.as_ref().unwrap().item(1).clone();
            w.answered(Ask::Completion, json!([{ "label": "some" }, { "label": "sort" }]), window, cx);
            w.take_completion(&drawn);
            assert_eq!((w.text().starts_with("ssome text\n"), w.completions()), (true, vec!["some".to_string(), "sort".into()]));
            w.answered(Ask::Completion, json!([{ "label": "sum" }, { "label": "some" }, { "label": "sort" }]), window, cx);
        });
        click(cx, at);
        workspace.read_with(cx, |w, _| assert!(w.text().starts_with("sumsome text\n") && w.popup.is_none(), "{:?}", w.cursor()));
        assert_eq!(workspace.read_with(cx, |w, _| w.cursor()), Position { line: 0, utf16: 3 });
    }

    #[gpui::test]
    fn completions_that_only_look_the_same(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| {
            let at = |c: usize| json!({ "line": 0, "character": c });
            // The second replaces the whole word, and the last two remove something else too.
            let answer = |typed: usize, order: [usize; 4]| json!(order.map(|i| {
                let removed = json!([{ "range": { "start": at(typed + 3 + i), "end": at(typed + 4 + i) }, "newText": "" }]);
                json!({ "label": "member", "additionalTextEdits": if i < 2 { json!([]) } else { removed },
                    "textEdit": { "newText": "member", "range": { "start": at(0), "end": at(if i == 1 { typed + 4 } else { typed }) } } })
            }));
            for (row, wanted) in ["member_old + 1", "member + 1", "member_old  1", "member_old +1"].iter().enumerate() {
                for refreshed in [false, true] {
                    for clicked in [false, true] {
                        w.tab_mut().document = Document::new("_old + 1");
                        w.typed("me");
                        w.answered(Ask::Completion, answer(2, [0, 1, 2, 3]), window, cx);
                        let drawn = w.popup.as_ref().unwrap().item(row).clone();
                        // Around the list once, so that it's picked.
                        for _ in 0..if clicked { 0 } else { 4 + row } { w.run(&Run(Command::Down), window, cx); }
                        if refreshed {
                            w.typed("m");
                            w.answered(Ask::Completion, answer(3, [3, 2, 1, 0]), window, cx);
                        }
                        if clicked { w.take_completion(&drawn) } else { w.run(&Run(Command::Newline), window, cx) }
                        assert_eq!(w.text(), *wanted, "{row} {refreshed} {clicked}");
                    }
                }
            }
            // An import that goes right where you type.
            for refreshed in [false, true] {
                w.tab_mut().document = Document::new("");
                let answer = |typed: usize| json!(["one", "is_two"].map(|name| json!({ "label": name, "filterText": format!("i{name}"),
                    "additionalTextEdits": [{ "range": { "start": at(0), "end": at(0) }, "newText": format!("#include <{name}>\n") }],
                    "textEdit": { "newText": name, "range": { "start": at(0), "end": at(typed) } } })));
                w.list_wanted = Some((w.tab().id, 0));
                w.answered(Ask::Completion, answer(0), window, cx);
                w.run(&Run(Command::Down), window, cx);
                let picked = w.popup.as_ref().map(|popup| popup.item(popup.selected).item.label.clone()).unwrap();
                w.typed("i");
                if refreshed { w.answered(Ask::Completion, answer(1), window, cx) }
                w.run(&Run(Command::Newline), window, cx);
                assert_eq!(w.text(), format!("#include <{picked}>\n{picked}"), "{refreshed}");
            }
            // Backspace can take an accent that comes after the cursor.
            w.tab_mut().document = Document::new("cafe\u{301}\n漢 = 0\n");
            w.tab_mut().document.set_selections(vec![Selection::cursor(4)]);
            let other = json!([{ "range": { "start": { "line": 1, "character": 0 }, "end": { "line": 1, "character": 1 } }, "newText": "x" }]);
            w.answered(Ask::Completion, json!([{ "label": "cafeteria", "additionalTextEdits": other }]), window, cx);
            assert!(w.popup.is_some());
            w.run(&Run(Command::DeleteLeft), window, cx);
            assert_eq!((w.text(), w.popup.is_some()), ("caf\n漢 = 0\n".into(), false));
            // One that's no longer there, though something looks like it.
            w.tab_mut().document = Document::new("_old + 1");
            w.typed("me");
            w.answered(Ask::Completion, answer(2, [0, 1, 2, 3]), window, cx);
            let drawn = w.popup.as_ref().unwrap().item(1).clone();
            w.answered(Ask::Completion, answer(2, [0, 0, 2, 3]), window, cx);
            w.take_completion(&drawn);
            assert_eq!((w.text(), w.popup.is_some()), ("me_old + 1".into(), true));
        });
    }

    /// An empty folder, and a session in it with a clean tab for each of these new files.
    fn session_with(name: &str, count: usize) -> (PathBuf, Vec<PathBuf>) {
        let folder = std::env::temp_dir().join(format!("editor-{name}-{}", std::process::id()));
        let _ = std::fs::remove_dir_all(&folder);
        std::fs::create_dir_all(&folder).unwrap();
        let folder = folder.canonicalize().unwrap();
        let files: Vec<PathBuf> = (0..count).map(|i| folder.join(format!("{i}.txt"))).collect();
        let tabs = files.iter().map(|file| {
            std::fs::write(file, "old\n").unwrap();
            SavedTab { path: Some(file.clone()), disk: files::stamp(file), unsaved: None, selections: vec![], scroll: (0., 0.) }
        });
        let versions: Vec<_> = (0..count as u64).map(|i| (i, 0)).collect();
        Store::take(&folder.join("store")).unwrap().unwrap().write(&Session { tabs: tabs.collect(), ..Default::default() }, &versions, 1).unwrap();
        (folder.join("store"), files)
    }

    fn close(workspace: &gpui::Entity<Workspace>, cx: &mut VisualTestContext) {
        workspace.update_in(cx, |w, window, _| {
            w.session = None;
            window.remove_window();
        });
        cx.run_until_parked();
    }

    #[gpui::test]
    fn tabs_that_come_back_late_leave_you_alone(cx: &mut TestAppContext) {
        let (store, files) = session_with("late-tabs", 3);
        for command in [Command::Goto, Command::Problems, Command::Settings, Command::New] {
            let (workspace, cx) = cx.add_window_view(Workspace::new);
            workspace.update_in(cx, |w, window, cx| w.restore(&store, vec![], window, cx));
            // One file is back, and the others are still being read.
            while workspace.read_with(cx, |w, _| w.arriving.len() != 2) { assert!(cx.executor().tick()); }
            workspace.update_in(cx, |w, window, cx| {
                w.run(&Run(command), window, cx);
                w.replace_text_in_range(None, "s", window, cx);
                w.replace_and_mark_text_in_range(None, "´", None, window, cx);
            });
            let before = workspace.read_with(cx, |w, _| (w.front, w.goto.is_some(), w.marked.clone(), w.tab().id));
            cx.run_until_parked();
            workspace.update_in(cx, |w, window, cx| {
                assert_eq!((w.front, w.goto.is_some(), w.marked.clone(), w.tab().id), before, "{command:?}");
                w.replace_text_in_range(None, "é", window, cx);
                let input = w.input_document();
                let typed = input.slice(0..input.len());
                assert_eq!((typed.as_str(), w.tabs.iter().filter(|tab| tab.text() == "old\n").count()), ("sé", 3), "{command:?}");
            });
            close(&workspace, cx);
        }
        // Also while the session itself is still being read, and with unsaved text in it.
        let tab = SavedTab { path: None, disk: None, unsaved: Some("draft".into()), selections: vec![], scroll: (0., 0.) };
        Store::take(&store).unwrap().unwrap().write(&Session { tabs: vec![tab], ..Default::default() }, &[(1, 1)], 1).unwrap();
        for command in [Command::Goto, Command::Settings, Command::New] {
            let (workspace, cx) = cx.add_window_view(Workspace::new);
            workspace.update_in(cx, |w, window, cx| {
                // It was started with a file, too.
                w.restore(&store, vec![files[0].clone()], window, cx);
                w.run(&Run(command), window, cx);
            });
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| {
                let there = match command { Command::Goto => w.goto.is_some(), Command::Settings => w.front == Some(Page::Settings), _ => w.tab().wanted };
                assert!(there && ["draft", "old\n"].iter().all(|text| w.tabs.iter().any(|tab| tab.text() == *text)), "{command:?}");
            });
            close(&workspace, cx);
        }
    }

    #[gpui::test]
    fn a_rename_in_other_files_leaves_you_alone(cx: &mut TestAppContext) {
        let (_, files) = session_with("quiet-rename", 1);
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| {
            let edit = json!([{ "range": { "start": { "line": 0, "character": 0 }, "end": { "line": 0, "character": 3 } }, "newText": "new" }]);
            let changes = json!({ "changes": { format!("file://{}", files[0].display()): edit } });
            w.answered(Ask::Rename("old".into(), SystemTime::now()), changes, window, cx);
            w.run(&Run(Command::Goto), window, cx);
        });
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert!(w.goto.is_some() && w.tabs.iter().any(|tab| tab.path.as_ref() == Some(&files[0]) && tab.text() == "new\n")));
    }

    #[gpui::test]
    fn saving_over_a_file_that_is_coming_back_leaves_one_tab(cx: &mut TestAppContext) {
        let (store, files) = session_with("one-tab", 2);
        // At any moment of the save.
        for ticks in 0..12 {
            std::fs::write(&files[1], "old\n").unwrap();
            let (workspace, cx) = cx.add_window_view(Workspace::new);
            workspace.update_in(cx, |w, window, cx| w.restore(&store, vec![], window, cx));
            while workspace.read_with(cx, |w, _| w.arriving.len() != 1) { assert!(cx.executor().tick()); }
            workspace.update_in(cx, |w, window, cx| {
                w.new_file();
                w.typed("mine");
                w.run(&Run(Command::SaveAs), window, cx);
            });
            for _ in 0..ticks { cx.executor().tick(); }
            cx.simulate_new_path_selection(|_| Some(files[1].clone()));
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| assert_eq!(w.tabs.iter().filter(|tab| tab.path.as_ref() == Some(&files[1])).count(), 1, "{ticks}"));
            close(&workspace, cx);
        }
        // If the save fails, the tab that was coming back still does, with its place in the file.
        for ticks in 0..12 {
            let (store, files) = session_with("one-tab-fails", 2);
            std::fs::set_permissions(&files[1], std::os::unix::fs::PermissionsExt::from_mode(0o400)).unwrap();
            let (workspace, cx) = cx.add_window_view(Workspace::new);
            workspace.update_in(cx, |w, window, cx| w.restore(&store, vec![], window, cx));
            while workspace.read_with(cx, |w, _| w.arriving.len() != 1) { assert!(cx.executor().tick()); }
            workspace.update_in(cx, |w, window, cx| {
                w.new_file();
                w.typed("mine");
                w.write(w.active, files[1].clone(), Over::Agreed(files::stamp(&files[1])), SystemTime::now(), window, cx);
            });
            for _ in 0..ticks { cx.executor().tick(); }
            cx.run_until_parked();
            cx.executor().advance_clock(Duration::from_millis(300));
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| {
                assert_eq!(w.tab_names(), ["0.txt", "1.txt", "untitled"], "{ticks}");
                assert!(w.arriving.is_empty() && w.text() == "mine");
            });
            close(&workspace, cx);
        }
        // Unsaved text that comes back for it gets a tab of its own, but only if the save works.
        for (mode, both) in [(0o400, false), (0o600, true)] {
            let mut outcomes = vec![];
            for ticks in 0..12 {
                let (_, files) = session_with("one-tab-draft", 1);
                std::fs::set_permissions(&files[0], std::os::unix::fs::PermissionsExt::from_mode(mode)).unwrap();
                let (workspace, cx) = with(cx, "mine");
                let disk = files::stamp(&files[0]);
                workspace.update_in(cx, |w, window, cx| w.write(w.active, files[0].clone(), Over::Agreed(disk), SystemTime::now(), window, cx));
                for _ in 0..ticks { cx.executor().tick(); }
                let id = workspace.update(cx, |w, _| {
                    let tab = SavedTab { path: Some(files[0].clone()), disk, unsaved: None, selections: vec![], scroll: (0., 0.) };
                    w.add_restored(0, tab, Document::unsaved("draft".into()))
                });
                cx.run_until_parked();
                workspace.read_with(cx, |w, _| {
                    let draft = &w.tabs[w.index_of(id).unwrap()];
                    let saved = std::fs::read_to_string(&files[0]).unwrap() == "mine";
                    assert_eq!(draft.text(), "draft");
                    assert_eq!((draft.path.as_ref(), draft.disk), if saved { (None, None) } else { (Some(&files[0]), disk) }, "{ticks}");
                    assert_eq!(w.tabs.iter().filter(|tab| tab.path.as_ref() == Some(&files[0])).count(), 1);
                    assert_eq!(w.message().contains("in a separate tab"), saved, "{}", w.message());
                    outcomes.push(saved);
                });
                close(&workspace, cx);
            }
            assert_eq!((outcomes.contains(&true), outcomes.contains(&false)), (both, true));
        }
    }

    #[gpui::test]
    fn a_cancelled_save_leaves_undo_as_it_was(cx: &mut TestAppContext) {
        let (_, files) = session_with("cancelled", 1);
        for (cancelled, undone) in [(true, "old\n"), (false, "aold\n")] {
            std::fs::write(&files[0], "old\n").unwrap();
            let (workspace, cx) = cx.add_window_view(Workspace::new);
            workspace.update_in(cx, |w, window, cx| w.open(files[0].clone(), window, cx));
            cx.run_until_parked();
            std::fs::write(&files[0], "other").unwrap();
            workspace.update_in(cx, |w, window, cx| { w.typed("a"); w.run(&Run(Command::Save), window, cx); });
            cx.run_until_parked();
            cx.simulate_prompt_answer(if cancelled { "Cancel" } else { "Replace" });
            cx.run_until_parked();
            workspace.update_in(cx, |w, window, cx| {
                w.typed("b");
                w.run(&Run(Command::Undo), window, cx);
                assert_eq!(w.text(), undone);
            });
            close(&workspace, cx);
        }
    }

    #[gpui::test]
    fn a_save_writes_what_was_there_when_you_asked(cx: &mut TestAppContext) {
        let (_, files) = session_with("asked", 1);
        let (workspace, cx) = with(cx, "");
        workspace.update_in(cx, |w, window, cx| w.open(files[0].clone(), window, cx));
        cx.run_until_parked();
        // Another program changes the file, and you type on before you're asked about that.
        for (again, wanted, modified) in [(false, "aold\n", true), (true, "ababold\n", false)] {
            std::fs::write(&files[0], "theirs\n").unwrap();
            workspace.update_in(cx, |w, window, cx| {
                w.typed("a");
                w.save(w.active, window, cx);
                w.typed("b");
                if again { w.save(w.active, window, cx); }
            });
            cx.run_until_parked();
            assert_eq!(std::fs::read_to_string(&files[0]).unwrap(), "theirs\n");
            cx.simulate_prompt_answer("Replace");
            cx.run_until_parked();
            assert!(!cx.has_pending_prompt());
            assert_eq!(std::fs::read_to_string(&files[0]).unwrap(), wanted);
            workspace.read_with(cx, |w, _| assert_eq!((w.is_modified(), w.tab().saving.is_some()), (modified, false)));
        }
        // The first save gives a file its name, so another one doesn't ask for it.
        let name = files[0].with_file_name("new.txt");
        workspace.update_in(cx, |w, window, cx| {
            w.new_file();
            w.typed("one");
            w.save(w.active, window, cx);
        });
        cx.simulate_new_path_selection(|_| Some(name.clone()));
        while workspace.read_with(cx, |w, _| w.tab().saving.is_none()) { assert!(cx.executor().tick()); }
        workspace.update_in(cx, |w, window, cx| {
            w.typed(" two");
            w.save(w.active, window, cx);
        });
        assert!(!cx.did_prompt_for_new_path());
        cx.run_until_parked();
        assert_eq!(std::fs::read_to_string(&name).unwrap(), "one two");
        workspace.read_with(cx, |w, _| assert!(!w.is_modified()));
    }

    #[gpui::test]
    fn an_empty_tab_comes_back(cx: &mut TestAppContext) {
        let (store, files) = session_with("empty-tab", 1);
        for (tabs, names) in [(false, vec!["untitled"]), (true, vec!["untitled", "0.txt"])] {
            let _ = std::fs::remove_dir_all(&store);
            for first in [true, false] {
                let (workspace, cx) = cx.add_window_view(Workspace::new);
                workspace.update_in(cx, |w, window, cx| w.restore(&store, vec![], window, cx));
                cx.run_until_parked();
                if first && tabs {
                    workspace.update_in(cx, |w, window, cx| { w.run(&Run(Command::New), window, cx); w.open(files[0].clone(), window, cx); });
                    cx.run_until_parked();
                }
                // Without any, there's nothing open the next time either.
                workspace.read_with(cx, |w, _| assert_eq!((w.tab_names(), w.nothing_open()), (names.iter().map(|name| name.to_string()).collect(), !tabs), "{first}"));
                workspace.update(cx, |w, _| assert!(w.save_session()));
                close(&workspace, cx);
            }
        }
    }

    #[gpui::test]
    fn the_last_folder_neither_holds_up_the_session_nor_replaces_a_newer_one(cx: &mut TestAppContext) {
        let (store, files) = session_with("folder", 1);
        let (old, new) = (store.with_file_name("old"), store.with_file_name("new"));
        std::fs::create_dir(&new).unwrap();
        let tab = SavedTab { path: None, disk: None, unsaved: Some("draft".into()), selections: vec![], scroll: (0., 0.) };
        let session = Session { tabs: vec![tab], folder: Some(old.clone()), folders: vec![old.clone()], recent: files.clone(), ..Default::default() };
        for (exists, choose, wanted) in [(false, false, None), (true, false, Some(&old)), (true, true, Some(&new))] {
            if exists { let _ = std::fs::create_dir(&old); }
            Store::take(&store).unwrap().unwrap().write(&session, &[(1, 1)], 1).unwrap();
            let (workspace, cx) = cx.add_window_view(Workspace::new);
            workspace.update_in(cx, |w, window, cx| {
                w.restore(&store, vec![], window, cx);
                if choose { w.run(&Run(Command::OpenFolder), window, cx); }
            });
            if choose {
                cx.simulate_path_prompt_response(|_| Some(vec![new.clone()]));
                while workspace.read_with(cx, |w, _| w.folder.as_ref() != Some(&new)) { assert!(cx.executor().tick()); }
            }
            while workspace.read_with(cx, |w, _| w.restoring) { assert!(cx.executor().tick()); }
            // Whether the folder is still there isn't known yet.
            workspace.read_with(cx, |w, _| assert_eq!((w.text().as_str(), w.folder.as_ref()), ("draft", Some(if choose { &new } else { &old }))));
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| {
                assert_eq!(w.folder.as_ref(), wanted);
                assert_eq!(w.folders, if choose { vec![new.clone(), old.clone()] } else { vec![old.clone()] });
                assert_eq!(w.recent, files);
            });
            close(&workspace, cx);
        }
    }

    #[gpui::test]
    fn a_slow_drive_never_blocks_the_window(cx: &mut TestAppContext) {
        let (_, files) = session_with("slow-drive", 2);
        let link = files[0].with_file_name("link.txt");
        std::os::unix::fs::symlink(&files[0], &link).unwrap();
        let (workspace, cx) = with(cx, "");
        let open = |cx: &mut VisualTestContext, path: &Path| {
            workspace.update_in(cx, |w, window, cx| w.open(path.to_path_buf(), window, cx));
            cx.run_until_parked();
        };
        open(cx, &files[0]);
        open(cx, &files[1]);
        open(cx, &link);
        workspace.read_with(cx, |w, _| assert_eq!((w.tab().path.as_ref(), w.tabs.len()), (Some(&files[0]), 4), "it's the same file"));
        // An open file can become a link to another one, such as in another branch.
        std::fs::remove_file(&files[1]).unwrap();
        std::os::unix::fs::symlink(&files[0], &files[1]).unwrap();
        workspace.update(cx, |w, cx| w.activate(1, cx));
        open(cx, &files[1]);
        workspace.read_with(cx, |w, _| assert_eq!((w.tab().path.as_ref(), w.tabs.len()), (Some(&files[0]), 4)));
        // Another program changes it. Asking the drive about that happens in the background, so
        // nothing is known yet right after pressing the keys.
        std::fs::write(&files[0], "theirs\n").unwrap();
        for answer in ["Cancel", "Replace"] {
            workspace.update_in(cx, |w, window, cx| {
                w.typed("a");
                for command in [Command::Save, Command::CloseTab] { w.run(&Run(command), window, cx); }
            });
            assert!(!cx.has_pending_prompt());
            cx.run_until_parked();
            assert!(cx.pending_prompt().unwrap().0.contains("changed by another program"));
            assert_eq!(std::fs::read_to_string(&files[0]).unwrap(), "theirs\n");
            cx.simulate_prompt_answer(answer);
            cx.run_until_parked();
            assert!(!cx.has_pending_prompt());
            // It only closes if it was saved.
            workspace.read_with(cx, |w, _| assert_eq!(w.tabs.iter().any(|tab| tab.path.as_ref() == Some(&files[0])), answer == "Cancel"));
        }
        assert_eq!(std::fs::read_to_string(&files[0]).unwrap(), "aaold\n");
    }

    #[gpui::test]
    fn an_unfinished_save_doesnt_keep_the_computer_on(cx: &mut TestAppContext) {
        let (store, _) = session_with("unfinished", 1);
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        workspace.update_in(cx, |w, window, cx| w.restore(&store, vec![], window, cx));
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            w.typed("mine");
            w.save(w.active, window, cx);
            assert!(!w.may_close(window, cx));
        });
        assert!(cx.cx.update(crate::quit::may_quit));
        // ⌘Q and the red button only give it a moment.
        let long_ago = |w: &mut Workspace| w.tab_mut().save_began = w.tab().save_began.and_then(|began| began.checked_sub(Duration::from_secs(3)));
        workspace.update_in(cx, |w, window, cx| {
            long_ago(w);
            assert!(w.may_close(window, cx));
        });
        // If the session can't have the text either, it asks, and doesn't wait for the save.
        let allow = |mode: u32| std::fs::set_permissions(&store, std::os::unix::fs::PermissionsExt::from_mode(mode)).unwrap();
        allow(0o500);
        for back in [false, true] {
            workspace.update_in(cx, |w, window, cx| {
                w.typed("more ");
                // The text is as it was before the save, but that may still be written.
                if back { while w.tab().document.is_modified() { w.run(&Run(Command::Undo), window, cx); } }
            });
            assert!(!cx.cx.update(crate::quit::may_quit) && cx.has_pending_prompt(), "{back}");
            workspace.update(cx, |w, _| w.asking_to_close = false);
        }
        workspace.update_in(cx, |w, window, cx| {
            w.run(&Run(Command::Quit), window, cx);
            assert!(w.asking_to_close);
        });
        allow(0o700);
        for _ in 0..3 { cx.simulate_prompt_answer("Go Back"); }
        cx.run_until_parked();
        close(&workspace, cx);
        assert_eq!(Store::take(&store).unwrap().unwrap().read().0.tabs[0].unsaved, Some("mineold\n".into()));
    }

    #[gpui::test]
    fn a_file_that_opens_late_doesnt_take_your_typing(cx: &mut TestAppContext) {
        let (_, files) = session_with("late-file", 4);
        let (workspace, cx) = with(cx, "A");
        cx.run_until_parked();
        let open = |cx: &mut VisualTestContext, file: usize, then: Then| {
            workspace.update_in(cx, |w, window, cx| w.open_then(files[file].clone(), then, window, cx));
        };
        open(cx, 0, Then::Show);
        workspace.update_in(cx, |w, window, cx| w.replace_text_in_range(None, "x", window, cx));
        cx.run_until_parked();
        open(cx, 1, Then::GoTo(Position { line: 1, utf16: 0 }, None));
        workspace.update_in(cx, |w, window, cx| w.run(&Run(Command::Goto), window, cx));
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            assert!(w.goto.is_some() && w.message.contains("1.txt"), "{}", w.message);
            w.run(&Run(Command::Cancel), window, cx);
            w.replace_text_in_range(None, "y", window, cx);
            assert_eq!(w.text(), "xyA");
            assert_eq!(w.tab_names()[1..], ["untitled", "0.txt", "1.txt"]);
            w.activate(3, cx);
            assert_eq!(w.cursor().line, 1);
        });
        // A click counts too.
        open(cx, 2, Then::Show);
        cx.simulate_click(gpui::point(gpui::px(300.), gpui::px(300.)), Default::default());
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!((w.active, w.tabs.len()), (3, 5)));
        // If you do nothing else, you go there.
        open(cx, 3, Then::Show);
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!(w.active, 5));
        // A file that's open already gets what you type at once.
        workspace.update_in(cx, |w, window, cx| {
            let result = editor_runner::TestResult {
                name: String::new(), status: editor_runner::Status::Failed, millis: 0., message: String::new(), sides: None,
                place: Some((files[1].clone(), 2)), code: String::new(), output: String::new(),
            };
            w.tests.results = vec![result];
            w.run(&Run(Command::NextFailure), window, cx);
            w.replace_text_in_range(None, "z", window, cx);
            w.tests = Tests::default();
            w.open(files[0].clone(), window, cx);
            w.replace_text_in_range(None, "z", window, cx);
        });
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!([2, 3, 5].map(|tab| w.tabs[tab].text()), ["zold\n", "old\nz", "old\n"]));
    }

    #[gpui::test]
    fn a_click_that_goes_to_a_definition_selects_nothing_there(cx: &mut TestAppContext) {
        let (workspace, cx) = with(cx, "int f;\nint g = f;\n");
        workspace.update_in(cx, |w, window, cx| {
            w.tab_mut().path = Some("/a.cpp".into());
            w.mouse_down(15, 1, false, false, cx);
            let there = json!({ "uri": "file:///a.cpp", "range": { "start": { "line": 0, "character": 4 }, "end": { "line": 0, "character": 5 } } });
            w.answered(Ask::Definition, there, window, cx);
            // The hand moves a little before you let go.
            w.mouse_drag(12, cx);
            assert_eq!(w.tab().document.selections(), [Selection::cursor(4)]);
        });
    }

    #[gpui::test]
    fn what_arrives_late_leaves_the_goto_box_where_you_scrolled(cx: &mut TestAppContext) {
        let (_, files) = session_with("goto-scroll", 2);
        std::fs::write(&files[0], "line\n".repeat(500)).unwrap();
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        workspace.update_in(cx, |w, window, cx| w.open(files[0].clone(), window, cx));
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            w.open(files[1].clone(), window, cx);
            w.run(&Run(Command::Goto), window, cx);
            w.typed(":100");
            // It has been drawn, and you've scrolled on.
            (w.tab_mut().scroll, w.tab_mut().reveal) = ((0., 4000.), false);
        });
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            assert_eq!((w.tabs.len(), w.tab().scroll.1, w.cursor().line), (2, 4000., 99));
            w.run(&Run(Command::Newline), window, cx);
        });
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert!(w.cursor().line == 99 && w.tab().scroll.1 < 3000., "Enter still goes there"));
    }

    #[gpui::test]
    fn a_picked_function_stays_picked_when_the_file_changes(cx: &mut TestAppContext) {
        let (_, files) = session_with("goto-function", 1);
        let python = files[0].with_extension("py");
        std::fs::write(&python, "def one():\n    pass\ndef two():\n    pass\n").unwrap();
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        workspace.update_in(cx, |w, window, cx| {
            let server = ("Python", languages::for_path(&python).unwrap().root(&python));
            let client = Client::start("/bin/cat", &[], std::ffi::OsStr::new(""), Path::new("/"), json!({}), |_| {}).unwrap();
            w.servers.insert(server, Server::new(9, Some(client)));
            w.open(python.clone(), window, cx);
        });
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| { w.run(&Run(Command::Goto), window, cx); w.typed("@"); cx.notify(); });
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            w.run(&Run(Command::Down), window, cx);
            // As when formatting finishes.
            w.tab_mut().document.edit(vec![Edit { range: 0..0, text: "import os\n\n".into() }]);
            w.changed(w.active);
            cx.notify();
        });
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| w.run(&Run(Command::Newline), window, cx));
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!((w.goto.is_none(), w.cursor().line), (true, 4)));
    }

    #[gpui::test]
    fn what_arrives_late_leaves_the_row_you_picked(cx: &mut TestAppContext) {
        let (_, files) = session_with("goto-picked", 3);
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        workspace.update_in(cx, |w, window, cx| w.open(files[0].clone(), window, cx));
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| {
            w.recent = files.iter().rev().cloned().collect();
            w.run(&Run(Command::Goto), window, cx);
            // The rest of the folder isn't there yet.
            w.run(&Run(Command::Down), window, cx);
        });
        cx.run_until_parked();
        workspace.update_in(cx, |w, window, cx| w.run(&Run(Command::Newline), window, cx));
        cx.run_until_parked();
        workspace.read_with(cx, |w, _| assert_eq!(w.tab().path.as_ref(), Some(&files[1])));
    }

    /// The empty tab it was opened over is gone then.
    #[gpui::test]
    fn the_goto_box_works_in_a_file_that_opens_behind_it(cx: &mut TestAppContext) {
        let (store, files) = session_with("goto-behind", 1);
        std::fs::write(&files[0], "def one():\n    pass\ndef two():\n    pass\n").unwrap();
        let python = files[0].with_extension("py");
        std::fs::copy(&files[0], &python).unwrap();
        let server = ("Python", languages::for_path(&python).unwrap().root(&python));
        for from_session in [true, false] {
            // What you've typed before it's there, and after.
            for (before, after, end, line) in [
                (":", "3", Command::Newline, 2), (":3", "", Command::Newline, 2), ("@", "two", Command::Newline, 2),
                ("@two", "", Command::Newline, 2), (":3", "", Command::Cancel, 1), (":", "3", Command::Cancel, 1),
            ] {
                // Text files have no functions.
                if from_session && before.starts_with('@') { continue; }
                let (workspace, cx) = cx.add_window_view(Workspace::new);
                workspace.update_in(cx, |w, window, cx| {
                    // No need to start a real one.
                    let client = Client::start("/bin/cat", &[], std::ffi::OsStr::new(""), Path::new("/"), json!({}), |_| {}).unwrap();
                    w.servers.insert(server.clone(), Server::new(9, Some(client)));
                    if from_session {
                        w.restore(&store, vec![], window, cx);
                    } else {
                        let file = if before.starts_with('@') { &python } else { &files[0] };
                        w.open_then(file.clone(), Then::GoTo(Position { line: 1, utf16: 0 }, None), window, cx);
                    }
                    w.run(&Run(Command::Goto), window, cx);
                    w.typed(before);
                });
                cx.run_until_parked();
                workspace.update_in(cx, |w, window, cx| {
                    assert!(w.goto.is_some() && w.tab().path.is_some());
                    if !after.is_empty() { w.typed(after); }
                    w.run(&Run(end), window, cx);
                    let line = if from_session && end == Command::Cancel { 0 } else { line };
                    assert_eq!(w.cursor().line, line, "{from_session} {before} {after} {end:?}");
                });
                close(&workspace, cx);
            }
            // Or you press Enter before it's there, and perhaps do something else after that.
            for (then, line) in [(None, 2), (Some(Command::ToggleTests), if from_session { 0 } else { 1 })] {
                let (workspace, cx) = cx.add_window_view(Workspace::new);
                workspace.update_in(cx, |w, window, cx| {
                    if from_session {
                        w.restore(&store, vec![], window, cx);
                    } else {
                        w.open_then(files[0].clone(), Then::GoTo(Position { line: 1, utf16: 0 }, None), window, cx);
                    }
                    w.run(&Run(Command::GotoLine), window, cx);
                    w.typed("3");
                    for command in std::iter::once(Command::Newline).chain(then) { w.run(&Run(command), window, cx); }
                });
                cx.run_until_parked();
                workspace.read_with(cx, |w, _| assert_eq!((w.tab().path.as_ref(), w.goto.is_some(), w.cursor().line), (Some(&files[0]), false, line), "{from_session} {then:?}"));
                close(&workspace, cx);
            }
        }
    }

    #[gpui::test]
    fn escape_goes_back_in_a_file_that_opened_behind_the_box(cx: &mut TestAppContext) {
        let (store, files) = session_with("goto-escape", 1);
        std::fs::write(&files[0], "line\n".repeat(500)).unwrap();
        // It was left with the cursor at the start, but scrolled down.
        let tab = SavedTab { path: Some(files[0].clone()), disk: None, unsaved: None, selections: vec![Selection::cursor(0)], scroll: (0., 2000.) };
        Store::take(&store).unwrap().unwrap().write(&Session { tabs: vec![tab], ..Default::default() }, &[(1, 0)], 1).unwrap();
        for from_session in [true, false] {
            let (workspace, cx) = cx.add_window_view(Workspace::new);
            workspace.update_in(cx, |w, window, cx| {
                if from_session {
                    w.restore(&store, vec![], window, cx);
                } else {
                    w.open_then(files[0].clone(), Then::GoTo(Position { line: 300, utf16: 0 }, None), window, cx);
                }
                w.run(&Run(Command::Goto), window, cx);
                w.typed(":1");
            });
            cx.run_until_parked();
            workspace.update_in(cx, |w, window, cx| {
                assert!(w.goto.is_some() && w.tab().path.is_some());
                assert_eq!((w.cursor().line, w.tab().scroll.1), (0, 0.), "it shows the first line");
                w.run(&Run(Command::Cancel), window, cx);
            });
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| {
                let scroll = w.tab().scroll.1;
                assert!(if from_session { scroll == 2000. } else { w.cursor().line == 300 && scroll > 2000. }, "{from_session} {scroll}");
            });
            close(&workspace, cx);
        }
    }

    #[gpui::test]
    fn a_late_definition_doesnt_take_your_typing(cx: &mut TestAppContext) {
        let (_, files) = session_with("late-definition", 3);
        let (workspace, cx) = cx.add_window_view(Workspace::new);
        for file in &files[..2] {
            workspace.update_in(cx, |w, window, cx| w.open(file.clone(), window, cx));
            cx.run_until_parked();
        }
        let key: ServerKey = ("C++", PathBuf::from("/"));
        workspace.update(cx, |w, _| drop(w.servers.insert(key.clone(), Server::new(9, None))));
        // It's in this file, in one that's open too, or in one that isn't.
        for (found, tabs) in [(1, 2), (0, 2), (2, 3)] {
            for meanwhile in [Some(Command::Goto), Some(Command::Find), Some(Command::Settings), Some(Command::LineEnd), None] {
                workspace.update_in(cx, |w, window, cx| {
                    w.activate(1, cx);
                    w.tab_mut().document.set_selections(vec![Selection::cursor(0)]);
                    let pending = Pending { ask: Ask::Definition, tab: w.tab().id, edits: w.edits, acts: w.acts, cursor: w.cursor() };
                    w.pending.insert((9, 1), pending);
                    if let Some(command) = meanwhile { w.run(&Run(command), window, cx); }
                    let at = json!({ "line": 1, "character": 0 });
                    let place = json!({ "uri": format!("file://{}", files[found].display()), "range": { "start": at, "end": at } });
                    w.server_event(key.clone(), 9, Event::Response { id: 1, result: Ok(place) }, window, cx);
                });
                cx.run_until_parked();
                workspace.update_in(cx, |w, window, cx| {
                    let went = (w.active, w.cursor().line) == (found, 1);
                    assert_eq!((went, w.tabs.len()), (meanwhile.is_none(), if went { tabs } else { 2 }), "{found} {meanwhile:?}");
                    match meanwhile {
                        Some(Command::Goto) => assert!(w.goto.is_some()),
                        Some(Command::Find) => assert!(w.find.focus.is_some()),
                        Some(Command::Settings) => assert!(w.front == Some(Page::Settings)),
                        _ => {}
                    }
                    w.run(&Run(Command::Cancel), window, cx);
                });
            }
        }
        // ⌘-click asks when the button goes down. Dragging on from there selects text.
        for (to, goes) in [(0, true), (2, false)] {
            workspace.update_in(cx, |w, window, cx| {
                w.activate(1, cx);
                w.mouse_down(0, 1, false, false, cx);
                let pending = Pending { ask: Ask::Definition, tab: w.tab().id, edits: w.edits, acts: w.acts, cursor: w.cursor() };
                w.pending.insert((9, 1), pending);
                w.mouse_drag(to, cx);
                let at = json!({ "line": 1, "character": 0 });
                let place = json!({ "uri": format!("file://{}", files[0].display()), "range": { "start": at, "end": at } });
                w.server_event(key.clone(), 9, Event::Response { id: 1, result: Ok(place) }, window, cx);
                w.mouse_up();
                assert_eq!((w.active == 0, w.selected()), (goes, vec![if goes { "" } else { "ol" }.to_string()]));
            });
        }
        // The answer comes at once, but the file it's in doesn't. By then, you've closed this one.
        // Or a save that was still running has.
        for (command, saved, names) in [(None, false, vec!["1.txt", "2.txt"]), (Some(Command::CloseTab), false, vec!["untitled"]), (None, true, vec!["untitled"])] {
            workspace.update_in(cx, |w, window, cx| {
                while !w.nothing_open() { w.remove_tab(w.tab().id, cx); }
                w.open(files[1].clone(), window, cx);
            });
            cx.run_until_parked();
            workspace.update_in(cx, |w, window, cx| {
                let at = json!({ "line": 1, "character": 0 });
                let place = json!({ "uri": format!("file://{}", files[2].display()), "range": { "start": at, "end": at } });
                w.answered(Ask::Definition, place, window, cx);
                if let Some(command) = command { w.run(&Run(command), window, cx); }
                if saved { w.remove_tab(w.tab().id, cx); }
            });
            cx.run_until_parked();
            workspace.read_with(cx, |w, _| assert_eq!((w.tab_names(), w.cursor().line), (names.iter().map(|name| name.to_string()).collect(), names.len() - 1)));
        }
    }

    #[test]
    fn small_edits_give_the_new_text() {
        let after = |old: &str, new: &str| {
            let mut document = Document::new(old);
            document.edit(small_edits(old, new));
            document.slice(0..document.len())
        };
        let mut random = 7u64;
        let mut below = |n: usize| {
            random = random.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
            (random >> 33) as usize % n
        };
        for (old, new) in [("", ""), ("", "a"), ("a", ""), ("a b", "a b"), ("é漢 x", "é 漢x\r\n")] {
            assert_eq!(after(old, new), new);
        }
        for _ in 0..3000 {
            let mut text = || (0..below(12)).map(|_| ["a", "b", " ", "  ", "\n", "(", "é"][below(7)]).collect::<String>();
            let (old, new) = (text(), text());
            assert_eq!(after(&old, &new), new, "{old:?}");
        }
        // Too different to compare.
        let (old, new) = ("a ".repeat(9000), "b\n".repeat(9000));
        assert_eq!(after(&old, &new), new);
        assert_eq!(small_edits("a=1\n# x\nb=2", "a = 1\n# x\nb = 2").len(), 4);
    }

    #[test]
    fn smallest_edit_gives_the_new_text() {
        for (old, new) in [("", "a"), ("a", ""), ("aa", "aaa"), ("aéb", "aèb"), ("x 漢 y", "x  漢 y"), ("ab", "ab")] {
            let mut text = old.to_string();
            if let Some(edit) = smallest_edit(old, new) {
                text.replace_range(edit.range, &edit.text);
            }
            assert_eq!(text, new);
        }
    }
}
