use editor::{keymap, look, session, settings_screen::data_folder, workspace::Workspace};
use gpui::{App, Bounds, Focusable, TitlebarOptions, WindowBounds, WindowOptions, point, prelude::*, px, size};
use std::path::PathBuf;

fn main() {
    let paths: Vec<PathBuf> = std::env::args_os().skip(1).map(PathBuf::from).collect();
    gpui_platform::application().run(move |cx: &mut App| {
        let mut problems = keymap::load(cx);
        problems.extend(look::load());
        look::match_window(cx);
        cx.on_window_closed(|cx, _| cx.quit()).detach();
        let folder = data_folder().join("session");
        let last = session::last_window(&folder)
            .map(|[x, y, width, height]| Bounds::new(point(px(x), px(y)), size(px(width.max(400.)), px(height.max(300.)))))
            // The screen it was on may be gone.
            .filter(|bounds| cx.displays().iter().any(|display| display.bounds().contains(&(bounds.origin + point(px(60.), px(10.))))));
        let bounds = last.unwrap_or_else(|| Bounds::centered(None, size(px(1100.), px(760.)), cx));
        let options = WindowOptions {
            window_bounds: Some(WindowBounds::Windowed(bounds)),
            // On a Mac the tabs are the title bar, so it's always in the theme's colours.
            titlebar: Some(TitlebarOptions {
                title: None,
                appears_transparent: cfg!(target_os = "macos"),
                traffic_light_position: cfg!(target_os = "macos").then(|| point(px(12.), px(11.))),
            }),
            ..Default::default()
        };
        let opening = cx.open_window(options, |window, cx| cx.new(|cx| Workspace::new(window, cx)));
        cx.spawn(async move |cx| {
            let window = opening.await?;
            cx.update(|cx| {
                window.update(cx, |workspace, window, cx| {
                    window.focus(&workspace.focus_handle(cx), cx);
                    cx.activate(true);
                    workspace.report_config_problems(problems);
                    workspace.restore(&folder, paths, window, cx);
                })
            })
        })
        .detach_and_log_err(cx);
    });
}
