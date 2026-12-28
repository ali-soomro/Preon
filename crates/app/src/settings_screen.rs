//! The settings screen, and running sync in the background.

use crate::{
    files::{self, Stamp}, keymap::{self, Command, Run},
    languages,
    look::{self, Layer, look},
    paint::*,
    synced::{SettingsFolder, Shared, SharedFiles, setting_key},
    workspace::*,
};
use editor_core::Document;
use editor_sync::{Change, Error, Remote, Report, Sync, TURNED_OFF, github};
use gpui::{Context, MouseButton, Window, div, prelude::*, px, rgb};
use serde_json::{Value, json};
use std::{
    collections::BTreeMap,
    path::PathBuf,
    sync::{Arc, atomic::{AtomicBool, Ordering}},
    time::{Duration, Instant, SystemTime},
};

pub(crate) struct SettingsScreen {
    /// The address of a repository, when you don't use GitHub.
    pub(crate) address: Document,
    /// Which layer clicks change.
    layer: Layer,
    values: BTreeMap<String, (Value, Layer)>,
    themes: Vec<String>,
    fonts: Vec<String>,
    problem: String,
}

/// Fonts made for code. Only the ones you have are offered.
const FONTS: &[&str] = &[
    "Menlo", "Monaco", "SF Mono", "JetBrains Mono", "Fira Code", "Cascadia Code", "Hack", "IBM Plex Mono",
    "Source Code Pro", "Consolas", "DejaVu Sans Mono", "Courier New",
];

#[derive(Default)]
pub(crate) struct SyncStatus {
    remote: Option<Remote>,
    running: bool,
    /// Tells apart the answer for this repository from one for an earlier choice.
    number: u64,
    /// Stops the sync that's running before it sends or changes anything more.
    cancelled: Arc<AtomicBool>,
    due: Option<Instant>,
    failures: u32,
    last: Option<Instant>,
    problem: String,
}

const EVERY: Duration = Duration::from_secs(60);

pub fn data_folder() -> PathBuf {
    std::env::var_os("EDITOR_DATA_DIR").map(PathBuf::from).unwrap_or_else(|| {
        PathBuf::from(std::env::var_os("HOME").unwrap_or_default()).join(".local/share").join(crate::NAME)
    })
}

/// The files of tabs with nothing unsaved, and the version that each shows.
type SavedTabs = Vec<(PathBuf, Option<Stamp>)>;

/// Everything in the settings folder. Reading it can take a while, for example if it's kept on
/// another computer.
struct Config {
    shortcuts: Vec<keymap::Binding>,
    look: look::Loaded,
    themes: Vec<String>,
    shared: SharedFiles,
    /// Files from the folder that are open and have changed: the version shown, and what's new.
    tabs: Vec<(PathBuf, Option<Stamp>, String, Stamp)>,
    problems: Vec<String>,
}

impl Config {
    fn read(tabs: SavedTabs) -> Self {
        let (shortcuts, mut problems) = keymap::read();
        let mut look = look::read();
        problems.append(&mut look.problems);
        let folder = std::fs::canonicalize(keymap::folder()).unwrap_or(keymap::folder());
        let changed = tabs.into_iter().filter(|(path, shown)| path.starts_with(&folder) && files::stamp(path) != *shown);
        let tabs = changed.filter_map(|(path, shown)| {
            let (text, disk) = files::read(&path).ok()?;
            Some((path, shown, text, disk?))
        });
        Config { shortcuts, look, themes: theme_names(), shared: SharedFiles::find(), tabs: tabs.collect(), problems }
    }
}

fn theme_names() -> Vec<String> {
    let own = look::theme_files().unwrap_or_default().into_iter().map(|(name, _)| name);
    look::BUILT_IN.iter().map(|name| name.to_string()).chain(own).collect()
}

fn remote_file() -> PathBuf {
    data_folder().join("sync-with.json")
}

fn saved_remote() -> Option<Remote> {
    let text = files::read_config(&remote_file()).ok()?;
    let address = serde_json::from_str::<Value>(&text).ok()?["address"].as_str()?.to_string();
    Remote::new(&address, languages::find("gh"), languages::search_path()).ok()
}

fn save_remote(remote: Option<&Remote>) -> Result<(), String> {
    let failed = |error: std::io::Error| format!("couldn't save the sync setting: {error}");
    let path = remote_file();
    match remote {
        Some(remote) => {
            std::fs::create_dir_all(data_folder()).map_err(failed)?;
            let text = json!({ "address": remote.address() }).to_string();
            files::write(&path, files::stamp(&path), std::iter::once(text.as_str())).map(drop).map_err(failed)
        }
        None => match std::fs::remove_file(&path) {
            Err(error) if error.kind() != std::io::ErrorKind::NotFound => Err(failed(error)),
            _ => Ok(()),
        },
    }
}

fn engine() -> Sync {
    // The name appears in the repository's history, so it says no more than it needs to.
    let kind = if cfg!(target_os = "macos") { "a Mac" } else if cfg!(windows) { "a Windows PC" } else { "a Linux PC" };
    Sync::new(data_folder().join("sync"), kind)
}

/// Writes down when you changed a setting, also while a sync is running. With a mistake in a file,
/// it waits until that's fixed.
pub(crate) fn notice() {
    let _ = engine().notice(&mut SettingsFolder::default());
}

/// Changes to the settings that couldn't be written down yet are kept when the editor quits.
pub(crate) fn keep_notes() {
    engine().keep_notes();
}

/// Notes for what saving one of these files is about to change. It never waits. `asked` is when
/// you asked for it, before anything was read.
pub(crate) fn note_save(shared: &Shared, asked: SystemTime, before: &str, after: &str) -> Vec<Change> {
    shared.changes(before, after).into_iter().map(|(name, value)| engine().note(&name, value, asked)).collect()
}

/// `new` is for a repository you've just chosen, which isn't remembered until it works.
fn sync(remote: &Remote, new: bool, cancelled: &AtomicBool) -> Result<Report, Error> {
    let engine = engine();
    // First, so that a change made without a connection keeps the time you made it.
    engine.notice(&mut SettingsFolder::default())?;
    github::check_private(remote)?;
    // Any window can turn it off, and that has to count for all of them.
    let allowed = || {
        !cancelled.load(Ordering::Relaxed) && (new || saved_remote().is_some_and(|saved| saved.address() == remote.address()))
    };
    engine.run(remote, &mut SettingsFolder::default(), &allowed)
}

impl Workspace {
    pub(crate) fn open_settings(&mut self, cx: &mut Context<Self>) {
        self.close_popups();
        self.find.focus = None;
        if self.settings.is_none() {
            let installed = cx.text_system().all_font_names();
            self.settings = Some(SettingsScreen {
                address: Document::new(""),
                layer: Layer::Everywhere,
                values: BTreeMap::new(),
                themes: vec![],
                fonts: FONTS.iter().filter(|font| installed.iter().any(|name| name == *font)).map(|font| font.to_string()).collect(),
                problem: String::new(),
            });
        }
        self.front = Some(Page::Settings);
        if let Some(screen) = &mut self.settings {
            (screen.values, screen.themes) = (look::current_values(), theme_names());
        }
    }


    pub(crate) fn close_settings(&mut self) {
        self.settings = None;
        self.front = None;
        self.marked = None;
    }

    /// Keys while the settings screen is in front. Returns whether the key was used.
    pub(crate) fn run_in_settings(&mut self, command: Command, cx: &mut Context<Self>) -> bool {
        match command {
            command if command.works_everywhere() => return false,
            Command::NextTab | Command::PreviousTab => self.activate(self.active, cx),
            Command::CloseTab | Command::Cancel => self.close_settings(),
            Command::Newline => self.sync_with_address(cx),
            command => {
                if let Some(screen) = &mut self.settings {
                    edit_text(&mut screen.address, command, 1, true, cx);
                }
                self.marked = None;
            }
        }
        true
    }

    fn set_setting(&mut self, name: &str, value: Option<Value>, cx: &mut Context<Self>) {
        let Some(screen) = &self.settings else { return };
        // If this computer has a value of its own, such as after zooming, that's the one you see. So
        // it's the one that changes, or a click would only change your other computers.
        let own = screen.values.get(name).is_some_and(|(_, layer)| *layer == Layer::ThisMachine);
        let layer = if own { Layer::ThisMachine } else { screen.layer };
        let problem = self.change_setting(name, value, layer, cx).err().unwrap_or_default();
        if let Some(screen) = &mut self.settings {
            screen.problem = problem;
        }
    }

    fn change_setting(&mut self, name: &str, value: Option<Value>, layer: Layer, cx: &mut Context<Self>) -> Result<(), String> {
        let asked = SystemTime::now();
        let file = look::settings_file(layer);
        let file = std::fs::canonicalize(&file).unwrap_or(file);
        if self.tabs.iter().any(|tab| tab.path.as_ref() == Some(&file) && (tab.document.is_modified() || tab.saving.is_some())) {
            return Err("That settings file is open with unsaved changes. Save or close it first.".into());
        }
        let synced = self.is_synced() && layer == Layer::Everywhere;
        // Before the change, so that a sync can't see that without this.
        let note = synced.then(|| engine().note(&setting_key(name), value.clone().unwrap_or_default(), asked));
        let (text, stamp) = look::change(name, value.as_ref(), layer)?;
        // It has nothing unsaved, or this wouldn't have got here.
        if let Some(index) = self.tabs.iter().position(|tab| tab.path.as_ref() == Some(&file)) {
            self.show_new_contents(index, &text, stamp);
        }
        if let Some(note) = note {
            note.made();
        }
        // At once, so that what comes next starts from it. The rest is up to `watch_config`.
        self.config_version += 1;
        self.apply_look(look::read(), cx);
        if synced {
            cx.background_spawn(async { notice() }).detach();
        }
        cx.notify();
        Ok(())
    }

    /// For tests: what a click on the settings screen does.
    pub fn set_shared_setting(&mut self, name: &str, value: Value, cx: &mut Context<Self>) -> Result<(), String> {
        self.change_setting(name, Some(value), Layer::Everywhere, cx)
    }

    /// For tests: what a button for this setting does.
    pub fn click_setting(&mut self, name: &str, value: Option<Value>, cx: &mut Context<Self>) {
        self.set_setting(name, value, cx);
    }

    /// Makes text bigger or smaller, or with `None` goes back. Only on this computer, because
    /// what's comfortable depends on the screen.
    pub(crate) fn zoom(&mut self, by: Option<f32>, cx: &mut Context<Self>) {
        let size = by.map(|by| json!((look().font_size + by).round() as i64));
        // Already as big or small as it gets.
        if size.as_ref().is_some_and(|size| look::check("font_size", size).is_err()) {
            return;
        }
        self.message = match self.change_setting("font_size", size, Layer::ThisMachine, cx) {
            Ok(()) => format!("Font size {}", look().font_size),
            Err(problem) => problem,
        };
    }

    fn saved_tabs(&self) -> SavedTabs {
        let saved = self.tabs.iter().filter(|tab| !tab.document.is_modified() && tab.saving.is_none());
        saved.filter_map(|tab| Some((tab.path.clone()?, tab.disk))).collect()
    }

    /// Returns any problems found.
    fn apply_config(&mut self, config: Config, cx: &mut Context<Self>) -> Vec<String> {
        self.config_version += 1;
        self.apply_look(config.look, cx);
        self.apply_shortcuts(config.shortcuts, cx);
        self.shared_files = config.shared;
        if let Some(screen) = &mut self.settings {
            screen.themes = config.themes;
        }
        for (path, before, text, disk) in config.tabs {
            // Not if you've changed or saved it since.
            let same = |tab: &Tab| tab.path.as_ref() == Some(&path) && tab.disk == before && !tab.document.is_modified() && tab.saving.is_none();
            if let Some(index) = self.tabs.iter().position(same) {
                self.show_new_contents(index, &text, disk);
            }
        }
        cx.notify();
        config.problems
    }

    fn apply_look(&mut self, found: look::Loaded, cx: &mut Context<Self>) {
        let before = look::look();
        let (row, height) = (before.line_height as f64, f32::from(self.bounds.size.height) as f64);
        let bigger = [found.look.font_size as f64 / before.font_size as f64, found.look.line_height as f64 / row];
        look::apply(found.look);
        look::match_window(cx);
        if let Some(screen) = &mut self.settings {
            screen.values = found.values;
        }
        // The same text stays in view. The cursor does too, if it was.
        if bigger != [1., 1.] {
            for tab in &mut self.tabs {
                let top = tab.document.line_of(tab.document.newest()) as f64 * row - tab.scroll.1;
                tab.reveal |= top >= 0. && top + row <= height;
                tab.scroll = (tab.scroll.0 * bigger[0], tab.scroll.1 * bigger[1]);
            }
        }
    }

    /// Notices changes to the files in the settings folder, whoever makes them.
    pub(crate) fn watch_config(&mut self, cx: &mut Context<Self>) {
        let stamps = || {
            let mut files = vec![keymap::user_file(), look::settings_file(Layer::Everywhere), look::settings_file(Layer::ThisMachine)];
            files.extend(look::theme_files().unwrap_or_default().into_iter().map(|(_, path)| path));
            files.into_iter().map(|path| (files::stamp(&path), path)).collect::<Vec<_>>()
        };
        cx.spawn(async move |this, cx| {
            let (mut last, shared) = cx.background_spawn(async move { (stamps(), SharedFiles::find()) }).await;
            this.update(cx, |this, _| this.shared_files = shared).ok();
            let mut remote = files::stamp(&remote_file());
            loop {
                cx.background_executor().timer(Duration::from_millis(500)).await;
                let now = cx.background_spawn(async move { stamps() }).await;
                let mut config = None;
                if now != last {
                    let Ok((version, tabs, synced)) = this.update(cx, |this, _| (this.config_version, this.saved_tabs(), this.is_synced())) else { break };
                    let reading = cx.background_spawn(async move {
                        if synced {
                            notice();
                        }
                        Config::read(tabs)
                    });
                    config = Some((version, reading.await));
                }
                last = now;
                let updated = this.update(cx, |this, cx| {
                    // Another window turned sync on or off.
                    let found = files::stamp(&remote_file());
                    if found != remote {
                        remote = found;
                        this.follow_saved_remote();
                        cx.notify();
                    }
                    if let Some((version, config)) = config {
                        if version == this.config_version {
                            let problems = this.apply_config(config, cx);
                            this.message = "Settings updated".into();
                            this.report_config_problems(problems);
                        } else {
                            // You changed something while this was reading. Look again.
                            last.clear();
                        }
                        // Several quick changes are sent together.
                        this.sync_soon(Duration::from_secs(2));
                    }
                    if std::mem::take(&mut this.config_outdated) {
                        last.clear();
                    }
                    if this.sync.due.is_some_and(|due| due <= Instant::now()) {
                        this.sync_now(cx);
                    }
                });
                if updated.is_err() {
                    break;
                }
            }
        })
        .detach();
    }

    // ---- Sync ----

    /// Whether changes to the settings matter to a sync, also to the very first one. That can have
    /// sent something before it failed, and sync can also be turned on again.
    pub(crate) fn is_synced(&self) -> bool {
        self.sync.remote.is_some() || self.sync.running || engine().has_tried()
    }

    pub(crate) fn start_sync(&mut self) {
        self.sync.remote = saved_remote();
        self.sync_soon(Duration::ZERO);
    }

    fn sync_soon(&mut self, wait: Duration) {
        if self.sync.remote.is_some() {
            let due = Instant::now() + wait;
            self.sync.due = Some(self.sync.due.map_or(due, |already| already.min(due)));
        }
    }

    /// You came back to the editor, so another machine may have changed something.
    pub(crate) fn window_activated(&mut self) {
        if self.sync.last.is_none_or(|last| last.elapsed() > Duration::from_secs(10)) {
            self.sync_soon(Duration::ZERO);
        }
    }

    pub fn sync_now(&mut self, cx: &mut Context<Self>) {
        let Some(remote) = self.sync.remote.clone() else {
            self.message = "Sync is off. Turn it on in the settings.".into();
            return cx.notify();
        };
        self.run_sync(move |cancelled| sync(&remote, false, cancelled).map(|report| (remote, report)), false, cx);
    }

    /// Finds or creates your private repository on GitHub, then syncs with it.
    pub fn sync_with_github(&mut self, cx: &mut Context<Self>) {
        self.run_sync(|cancelled| {
            let remote = github::set_up(languages::find("gh"), languages::search_path())?;
            sync(&remote, true, cancelled).map(|report| (remote, report))
        }, true, cx);
    }

    pub(crate) fn sync_with_address(&mut self, cx: &mut Context<Self>) {
        let Some(screen) = &self.settings else { return };
        let address = screen.address.slice(0..screen.address.len());
        if !address.trim().is_empty() {
            self.sync_with(address, cx);
        }
    }

    pub fn sync_with(&mut self, address: String, cx: &mut Context<Self>) {
        self.run_sync(move |cancelled| {
            let remote = Remote::new(&address, languages::find("gh"), languages::search_path())?;
            sync(&remote, true, cancelled).map(|report| (remote, report))
        }, true, cx);
    }

    fn run_sync(&mut self, work: impl FnOnce(&AtomicBool) -> Result<(Remote, Report), Error> + Send + 'static, new: bool, cx: &mut Context<Self>) {
        if self.sync.running {
            return;
        }
        self.sync.running = true;
        self.sync.due = None;
        self.sync.problem.clear();
        self.sync.number += 1;
        let number = self.sync.number;
        cx.notify();
        let cancelled = Arc::new(AtomicBool::new(false));
        self.sync.cancelled = cancelled.clone();
        let working = cx.background_spawn(async move { work(&cancelled) });
        cx.spawn(async move |this, cx| {
            let result = working.await;
            this.update(cx, |this, cx| {
                this.sync.running = false;
                cx.notify();
                // Turned off meanwhile.
                if this.sync.number != number {
                    return;
                }
                match result {
                    Ok((remote, report)) => {
                        this.sync.failures = 0;
                        this.sync.last = Some(Instant::now());
                        if new {
                            // Only remembered once it has worked.
                            this.sync.problem = save_remote(Some(&remote)).err().unwrap_or_default();
                            this.sync.remote = Some(remote);
                        }
                        if report.received > 0 {
                            // They're applied as soon as `watch_config` sees them.
                            let count = report.received;
                            this.message = format!("Synced {count} {} from another computer", if count == 1 { "change" } else { "changes" });
                        }
                        this.sync_soon(EVERY);
                    }
                    Err(Error(problem)) if problem == TURNED_OFF => this.follow_saved_remote(),
                    Err(Error(problem)) => {
                        this.sync.problem = problem;
                        // Without a connection, there's no point in trying every minute.
                        this.sync.failures += 1;
                        this.sync_soon(EVERY * (1 << this.sync.failures.min(4)) / 2);
                    }
                }
            })
            .ok();
        })
        .detach();
    }

    fn follow_saved_remote(&mut self) {
        let saved = saved_remote();
        if saved.as_ref().map(Remote::address) != self.sync.remote.as_ref().map(Remote::address) {
            self.sync.due = None;
            self.sync.last = None;
            self.sync.problem.clear();
            self.sync.remote = saved;
            self.sync_soon(Duration::ZERO);
        }
    }

    /// Stops syncing here. Your settings and the repository stay as they are.
    pub fn stop_sync(&mut self) {
        self.sync.cancelled.store(true, Ordering::Relaxed);
        self.sync.problem = save_remote(None).err().unwrap_or_default();
        if self.sync.problem.is_empty() {
            self.sync.remote = None;
        }
        self.sync.due = None;
        self.sync.number += 1;
    }

    pub fn is_syncing(&self) -> bool {
        self.sync.running
    }

    pub fn sync_summary(&self) -> String {
        let sync = &self.sync;
        let ago = |last: Instant| match last.elapsed().as_secs() {
            0..60 => "just now".to_string(),
            seconds @ 60..3600 => format!("{} min ago", seconds / 60),
            seconds => format!("{} h ago", seconds / 3600),
        };
        match (sync.running, &sync.remote, sync.last) {
            (true, ..) => "Syncing…".into(),
            _ if !sync.problem.is_empty() => format!("Sync problem: {}", sync.problem),
            (_, None, _) => "Sync is off".into(),
            (_, Some(_), Some(last)) => format!("Synced {}", ago(last)),
            (_, Some(_), None) => "Waiting to sync".into(),
        }
    }

    /// For the status bar: nothing, unless sync is on.
    pub(crate) fn sync_status(&self) -> Option<String> {
        let sync = &self.sync;
        (sync.remote.is_some() || sync.running).then(|| {
            if sync.problem.is_empty() || sync.running { self.sync_summary() } else { "Sync problem".into() }
        })
    }

    // ---- Drawing ----

    pub(crate) fn render_settings(&self, cx: &mut Context<Self>) -> Option<impl IntoElement + use<>> {
        let screen = self.settings.as_ref().filter(|_| self.front == Some(Page::Settings))?;
        type Act = Box<dyn Fn(&mut Workspace, &mut Window, &mut Context<Workspace>)>;
        let click = |label: String, on: bool, cx: &mut Context<Self>, act: Act| {
            button(label, on).on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                act(this, window, cx);
                cx.notify();
            }))
        };
        let run = |command: Command| -> Act { Box::new(move |this, window, cx| this.run(&Run(command), window, cx)) };
        let value = |name: &str| screen.values.get(name).map_or_else(|| look::default_value(name), |(value, _)| value.clone());
        let row = |label: &'static str| div().flex().gap_2().items_center().py_1().child(div().w(px(130.)).flex_none().child(label));
        let section = |text: &'static str| div().pt_5().pb_1().text_size(px(15.)).font_weight(gpui::FontWeight::SEMIBOLD).text_color(rgb(look().theme.text)).child(text);
        // Where a value comes from, and a way back.
        let origin = |name: &'static str, cx: &mut Context<Self>| {
            let layer = screen.values.get(name).map(|(_, layer)| *layer);
            let here = layer == Some(screen.layer) || layer == Some(Layer::ThisMachine);
            div()
                .flex()
                .gap_2()
                .children((layer == Some(Layer::ThisMachine)).then_some("only on this machine"))
                .children(here.then(|| click("Reset".into(), false, cx, Box::new(move |this, _, cx| this.set_setting(name, None, cx)))))
        };
        let choice = |name: &'static str, label: String, option: Value, cx: &mut Context<Self>| {
            // A theme from another computer can differ in capitals.
            let same = |a: &Value, b: &Value| a.as_str().zip(b.as_str()).is_some_and(|(a, b)| a.eq_ignore_ascii_case(b));
            let on = value(name) == option || same(&value(name), &option);
            click(label, on, cx, Box::new(move |this, _, cx| this.set_setting(name, Some(option.clone()), cx)))
        };
        let stepper = |name: &'static str, step: f64, cx: &mut Context<Self>| {
            let now = value(name).as_f64().unwrap_or(0.);
            let button = |label: &str, by: f64, cx: &mut Context<Self>| {
                let next = ((now + by) * 10.).round() / 10.;
                let next = if next.fract() == 0. { json!(next as i64) } else { json!(next) };
                click(label.into(), false, cx, Box::new(move |this, _, cx| {
                    if look::check(name, &next).is_ok() {
                        this.set_setting(name, Some(next.clone()), cx);
                    }
                }))
            };
            let (less, more) = (button("−", -step, cx), button("+", step, cx));
            div().flex().gap_2().items_center().child(less)
                .child(div().w(px(32.)).flex().justify_center().text_color(rgb(look().theme.text)).child(now.to_string())).child(more)
        };

        let mut themes = row("Theme").flex_wrap();
        for name in &screen.themes {
            themes = themes.child(choice("theme", name.clone(), json!(name), cx));
        }
        themes = themes.child(origin("theme", cx)).child(click("Copy this theme and edit it".into(), false, cx, Box::new(|this, window, cx| {
            match look::copy_theme() {
                Ok((name, path)) => {
                    this.set_setting("theme", Some(json!(name)), cx);
                    this.open(path, window, cx);
                }
                Err(error) => this.message = format!("Couldn't copy the theme: {error}"),
            }
        })));
        let mut fonts = row("Font").flex_wrap();
        for name in &screen.fonts {
            fonts = fonts.child(choice("font_family", name.clone(), json!(name), cx));
        }
        let fonts = fonts.child(origin("font_family", cx));
        let mut tabs = row("Tab size");
        for size in [2, 3, 4, 8] {
            tabs = tabs.child(choice("tab_size", size.to_string(), json!(size), cx));
        }
        let tabs = tabs.child(origin("tab_size", cx));
        let layer = |label: &'static str, layer: Layer, cx: &mut Context<Self>| {
            click(label.into(), screen.layer == layer, cx, Box::new(move |this, _, _| {
                if let Some(screen) = &mut this.settings {
                    screen.layer = layer;
                }
            }))
        };
        let layers = row("Changes apply to").child(layer("All my computers", Layer::Everywhere, cx)).child(layer("Only this one", Layer::ThisMachine, cx));

        let sync = &self.sync;
        let bad = !sync.problem.is_empty() && !sync.running;
        let status = div()
            .py_1()
            .text_color(rgb(if bad { look().theme.failed } else { look().theme.text }))
            .child(self.sync_summary());
        let controls = if let Some(remote) = &sync.remote {
            div()
                .flex()
                .flex_col()
                .child(row("Repository").child(remote.address().to_string()))
                .child(
                    div().flex().gap_2().pt_1()
                        .child(click("Sync now".into(), false, cx, Box::new(|this, _, cx| this.sync_now(cx))))
                        .child(click("Turn off on this computer".into(), false, cx, Box::new(|this, _, _| this.stop_sync()))),
                )
        } else {
            div()
                .flex()
                .flex_col()
                .child(div().flex().py_1().child(click("Sync with GitHub".into(), true, cx, Box::new(|this, _, cx| this.sync_with_github(cx)))))
                .child(format!(
                    "Creates a private repository called {} in your GitHub account, or uses it if it's there already.",
                    github::NAME
                ))
                .child(div().pt_3().child("Or use the address of any private, empty Git repository:"))
                .child(
                    div().flex().gap_2().items_center().py_1()
                        .child(render_box(&screen.address, true, &cx.entity()).flex_1().min_w_0().overflow_hidden().bg(rgb(look().theme.panel)))
                        .child(click("Use this".into(), false, cx, Box::new(|this, _, cx| this.sync_with_address(cx)))),
                )
        };

        Some(
            div().id("settings").flex_1().min_h_0().overflow_y_scroll().child(column().pt_6().pb_6()
                .child(heading("Settings"))
                .child(section("Appearance"))
                .child(layers)
                .child(themes)
                .child(fonts)
                .child(row("Font size").child(stepper("font_size", 1., cx)).child(origin("font_size", cx)))
                .child(row("Line height").child(stepper("line_height", 0.1, cx)).child(origin("line_height", cx)))
                .child(tabs)
                .children((!screen.problem.is_empty()).then(|| div().text_color(rgb(look().theme.failed)).child(screen.problem.clone())))
                .child(
                    div().flex().gap_2().pt_2()
                        .child(click("Keyboard shortcuts".into(), false, cx, run(Command::Keybindings)))
                        .child(click("Edit settings as text".into(), false, cx, run(Command::SettingsFile))),
                )
                .child(section("Sync"))
                .child("Keeps your settings, keyboard shortcuts and themes the same on all your computers.")
                .child(status)
                .child(controls)),
        )
    }

    pub(crate) fn open_settings_file(&mut self, window: &mut Window, cx: &mut Context<Self>) {
        let layer = self.settings.as_ref().map_or(Layer::Everywhere, |screen| screen.layer);
        let path = look::settings_file(layer);
        let created = if path.exists() {
            Ok(())
        } else {
            std::fs::create_dir_all(keymap::folder())
                .and_then(|()| files::write(&path, None, std::iter::once(look::new_settings_file(layer).as_str())).map(drop))
        };
        match created {
            Ok(()) => self.open(path, window, cx),
            Err(error) => self.message = format!("Couldn't create the settings file: {error}"),
        }
    }
}
