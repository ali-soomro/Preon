pub mod files;
mod goto;
mod jsonc;
pub mod keymap;
mod languages;
pub mod look;
mod paint;
pub mod problems;
pub mod quit;
mod search;
pub mod session;
pub mod settings_screen;
mod shortcuts_screen;
pub mod synced;
mod tests_panel;
pub mod workspace;

/// The name of the editor's folders. `mac/make-app.sh` and `github::NAME` have it too.
pub const NAME: &str = "preon";
