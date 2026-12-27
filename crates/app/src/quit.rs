//! Quitting, also from the Dock and by logging out or shutting down.

use crate::{keymap::QuitEditor, workspace::Workspace};
use gpui::App;

/// Call this once, when the editor starts.
pub fn watch(cx: &mut App) {
    // The window has the first say. This is for when it's minimised, because then nothing in it
    // gets to hear about the menu.
    cx.on_action(|_: &QuitEditor, cx| cx.quit());
    #[cfg(target_os = "macos")]
    ask_first(cx);
}

/// Whether the editor can end now. If not, the window asks what to do with unsaved files.
pub fn may_quit(cx: &mut App) -> bool {
    let windows = cx.windows().into_iter().filter_map(|window| window.downcast::<Workspace>());
    // A save that isn't done yet doesn't matter if the session has the text. The drive may not even
    // be there any more, and that shouldn't keep the computer from shutting down.
    windows.into_iter().all(|window| window.update(cx, |workspace, window, cx| workspace.save_session() || workspace.may_close(window, cx)).unwrap_or(true))
}

/// Makes the system ask before it ends the editor. GPUI only hears that it's ending.
#[cfg(target_os = "macos")]
fn ask_first(cx: &App) {
    use gpui::AsyncApp;
    use std::{cell::RefCell, ffi::{c_char, c_void}};
    thread_local! { static APP: RefCell<Option<AsyncApp>> = const { RefCell::new(None) }; }
    type Method = extern "C" fn(*mut c_void, *const c_void, *mut c_void) -> usize;
    #[link(name = "objc")]
    unsafe extern "C" {
        fn objc_getClass(name: *const c_char) -> *mut c_void;
        fn sel_registerName(name: *const c_char) -> *const c_void;
        fn class_addMethod(class: *mut c_void, name: *const c_void, method: Method, types: *const c_char) -> bool;
    }
    extern "C" fn should_terminate(_: *mut c_void, _: *const c_void, _: *mut c_void) -> usize {
        const CANCEL: usize = 0;
        const NOW: usize = 1;
        let app = APP.with_borrow(Clone::clone);
        if app.is_none_or(|app| app.update(may_quit)) { NOW } else { CANCEL }
    }
    APP.set(Some(cx.to_async()));
    // SAFETY: the names are C strings, and the method has the types that it's added with.
    unsafe {
        let class = objc_getClass(c"GPUIApplicationDelegate".as_ptr());
        if !class.is_null() {
            class_addMethod(class, sel_registerName(c"applicationShouldTerminate:".as_ptr()), should_terminate, c"Q@:@".as_ptr());
        }
    }
}
