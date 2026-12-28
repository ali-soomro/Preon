//! Asks macOS itself to end the editor, as the Dock does. No window is shown.

#[cfg(not(target_os = "macos"))]
fn main() {}

#[cfg(target_os = "macos")]
fn main() {
    use editor::{quit, workspace::Workspace};
    use gpui::{Focusable, TestAppContext};
    use std::ffi::{c_char, c_void};
    type Object = *mut c_void;
    #[link(name = "AppKit", kind = "framework")]
    unsafe extern "C" {}
    #[link(name = "objc")]
    unsafe extern "C" {
        fn objc_getClass(name: *const c_char) -> Object;
        fn sel_registerName(name: *const c_char) -> *const c_void;
        fn objc_msgSend();
    }
    // SAFETY: each of these takes at most one object, and returns one or nothing.
    let send = |to: Object, message: &std::ffi::CStr, with: Object| unsafe {
        let send: extern "C" fn(Object, *const c_void, Object) -> Object = std::mem::transmute(objc_msgSend as unsafe extern "C" fn());
        send(to, sel_registerName(message.as_ptr()), with)
    };
    let class = |name: &std::ffi::CStr| unsafe { objc_getClass(name.as_ptr()) };
    let none = std::ptr::null_mut();

    let folder = std::env::temp_dir().join(format!("editor-quit-{}", std::process::id()));
    // SAFETY: nothing else runs yet.
    unsafe {
        for name in ["EDITOR_CONFIG_DIR", "EDITOR_DATA_DIR", "EDITOR_PRACTICE_DIR"] { std::env::set_var(name, folder.join(name)); }
    }
    // Only the part that hears from the system is real. The window is a stand-in.
    drop(gpui_platform::headless());
    let app = send(class(c"NSApplication"), c"sharedApplication", none);
    let delegate = send(class(c"GPUIApplicationDelegate"), c"new", none);
    assert!(!app.is_null() && !delegate.is_null());
    send(app, c"setDelegate:", delegate);

    let mut cx = TestAppContext::single();
    cx.update(quit::watch);
    let (workspace, cx) = cx.add_window_view(Workspace::new);
    cx.update(|window, cx| window.focus(&workspace.focus_handle(cx), cx));
    cx.simulate_input("typed");
    assert!(!cx.has_pending_prompt());
    // There's no session, so the text would be lost. If nothing says no, this never returns.
    send(app, c"terminate:", none);
    assert!(cx.has_pending_prompt(), "it has to ask first");
    println!("quitting was cancelled, and the question is there");
    let _ = std::fs::remove_dir_all(&folder);
}
