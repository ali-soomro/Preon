//! Settings and themes: how the editor looks, and the files that decide it.
//!
//! Later layers win: the defaults, your settings (which can be synced), then the settings
//! for this machine only.

use crate::{jsonc, keymap};
use serde_json::{Value, json};
use std::{cell::RefCell, collections::BTreeMap, path::PathBuf, rc::Rc};

macro_rules! colors {
    ($($name:ident $night:literal $paper:literal $midnight:literal,)*) => {
        #[derive(Clone, Debug, PartialEq)]
        pub struct Theme { $(pub $name: u32),* }
        impl Theme {
            pub const NAMES: &[&str] = &[$(stringify!($name)),*];
            fn night() -> Self { Theme { $($name: $night),* } }
            fn paper() -> Self { Theme { $($name: $paper),* } }
            fn midnight() -> Self { Theme { $($name: $midnight),* } }
            fn color(&mut self, name: &str) -> Option<&mut u32> {
                match name { $(stringify!($name) => Some(&mut self.$name),)* _ => None }
            }
            fn all(&self) -> Vec<(&'static str, u32)> { vec![$((stringify!($name), self.$name)),*] }
        }
    };
}

colors! {
    // name     Night     Paper     Midnight
    background  0x1f262d  0xfbf9f4  0x000000,
    panel       0x171c22  0xefebe2  0x0e0e12,
    text        0xd8dee9  0x2e3440  0xf2f2f2,
    dim         0x7a8694  0x6d7280  0x9a9aa5,
    selected    0x3a4a5a  0xcfdceb  0x2f3f5f,
    accent      0xf9ae58  0xb8590b  0xffc466,
    found       0x4f4a35  0xf3e3a6  0x574a10,
    passed      0x99c794  0x2f7d32  0x7ee787,
    failed      0xec5f66  0xc62828  0xff7b72,
    warning     0xf9ae58  0xa65f00  0xffc466,
    info        0x6699cc  0x2a6fb0  0x79c0ff,
    comment     0x8a95a5  0x747a86  0x9a9aa5,
    constant    0xf97b58  0xb5451f  0xffa657,
    escape      0x5fb4b4  0x0f7b7b  0x56d4dd,
    function    0x6cb8e6  0x1f64a8  0x79c0ff,
    keyword     0xc695c6  0x8a3b9c  0xe29bff,
    number      0xf9ae58  0xa65f00  0xffc466,
    operator    0xf97b58  0xb5451f  0xffa657,
    property    0xe3c78a  0x7a5c12  0xf0dca0,
    string      0x99c794  0x3c7a35  0x9be99b,
    r#type      0x5fb4b4  0x0f7b7b  0x56d4dd,
}

pub const BUILT_IN: [&str; 3] = ["Night", "Paper", "Midnight"];

fn built_in(name: &str) -> Option<Theme> {
    match name {
        "Night" => Some(Theme::night()),
        "Paper" => Some(Theme::paper()),
        "Midnight" => Some(Theme::midnight()),
        _ => None,
    }
}

fn plain(name: &str) -> &str {
    name.trim_start_matches("r#")
}

/// Reads a theme file. Colours it leaves out come from the theme it's based on.
pub fn parse_theme(text: &str) -> Result<Theme, String> {
    let file = jsonc::object(text)?;
    let base = file.get("based_on").and_then(Value::as_str).unwrap_or("Night");
    let mut theme = built_in(base).ok_or_else(|| format!("\"based_on\" must be one of {}", BUILT_IN.join(", ")))?;
    let none = Default::default();
    let colors = match file.get("colors") {
        Some(Value::Object(colors)) => colors,
        None => &none,
        _ => return Err("\"colors\" must look like { ... }".into()),
    };
    for (name, value) in colors {
        let color = value.as_str().and_then(|text| text.strip_prefix('#')).filter(|text| text.len() == 6);
        let color = color.and_then(|text| u32::from_str_radix(text, 16).ok());
        let Some(color) = color else { return Err(format!("{name} must be a colour such as \"#1f262d\"")) };
        let full = Theme::NAMES.iter().find(|full| plain(full) == name);
        match full.and_then(|full| theme.color(full)) {
            Some(place) => *place = color,
            None => return Err(format!("there's no colour called \"{name}\"")),
        }
    }
    Ok(theme)
}

fn write_theme(theme: &Theme) -> String {
    let colors: Vec<String> = theme.all().iter().map(|(name, color)| format!("    \"{}\": \"#{color:06x}\"", plain(name))).collect();
    format!("// Change any colour, then save to see it. Colours you delete come from \"based_on\".\n{{\n  \"based_on\": \"Night\",\n  \"colors\": {{\n{}\n  }}\n}}\n", colors.join(",\n"))
}

/// Theme names become file names, on every computer they're synced to.
pub fn is_theme_name(name: &str) -> bool {
    !name.is_empty()
        && name.len() <= 60
        && name.chars().all(|c| c.is_ascii_alphanumeric() || " _-".contains(c))
        && name.trim() == name
        && !BUILT_IN.iter().any(|built_in| built_in.eq_ignore_ascii_case(name))
}

pub const MAX_THEME: u64 = 100_000;

pub fn themes_folder() -> PathBuf {
    keymap::folder().join("themes")
}

/// Your own themes: their names and files. Not being able to look isn't the same as there
/// being none, so that's an error.
pub fn theme_files() -> std::io::Result<Vec<(String, PathBuf)>> {
    let entries = match std::fs::read_dir(themes_folder()) {
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => return Ok(vec![]),
        entries => entries?,
    };
    let mut themes = vec![];
    for entry in entries {
        let path = entry?.path();
        let name = path.file_stem().and_then(|name| name.to_str()).unwrap_or("").to_string();
        if path.extension().is_some_and(|extension| extension == "json") && is_theme_name(&name) {
            themes.push((name, path));
        }
    }
    themes.sort();
    Ok(themes)
}

/// The file of a theme. Capitals don't matter, because on many computers they can't tell
/// files apart.
pub fn theme_file(name: &str) -> std::io::Result<Option<PathBuf>> {
    Ok(theme_files()?.into_iter().find(|(other, _)| other.eq_ignore_ascii_case(name)).map(|(_, path)| path))
}

/// Copies the current theme to a new file, ready to be changed.
pub fn copy_theme() -> std::io::Result<(String, PathBuf)> {
    std::fs::create_dir_all(themes_folder())?;
    let name = (1..).map(|i| if i == 1 { "My theme".to_string() } else { format!("My theme {i}") });
    let name = name.into_iter().find(|name| !themes_folder().join(format!("{name}.json")).exists()).unwrap();
    let path = themes_folder().join(format!("{name}.json"));
    crate::files::write(&path, None, std::iter::once(write_theme(&look().theme).as_str()))?;
    Ok((name, path))
}

/// The settings that exist: name, default, and what it's for.
pub const SETTINGS: &[(&str, &str)] = &[
    ("theme", "Colours. Night, Paper, Midnight, or the name of a file in themes/"),
    ("font_family", "A font that's installed on this computer"),
    ("font_size", "From 6 to 72"),
    ("line_height", "Space for each line, compared to the font size. From 1 to 3"),
    ("tab_size", "How many spaces a tab is worth. From 1 to 16"),
];

pub fn default_value(name: &str) -> Value {
    match name {
        "theme" => json!("Night"),
        "font_family" => json!("Menlo"),
        "font_size" => json!(14),
        "line_height" => json!(1.5),
        "tab_size" => json!(4),
        _ => Value::Null,
    }
}

/// Whether a value makes sense for a setting. An error if there's no such setting.
pub fn check(name: &str, value: &Value) -> Result<(), String> {
    let within = |low: f64, high: f64| value.as_f64().is_some_and(|number| (low..=high).contains(&number));
    let good = match name {
        "theme" => value.as_str().is_some_and(|name| BUILT_IN.contains(&name) || is_theme_name(name)),
        "font_family" => value.as_str().is_some_and(|name| !name.trim().is_empty() && name.len() < 200),
        "font_size" => within(6., 72.),
        "line_height" => within(1., 3.),
        "tab_size" => value.as_u64().is_some_and(|size| (1..=16).contains(&size)),
        _ => return Err(format!("there's no setting called \"{name}\"")),
    };
    if good { Ok(()) } else { Err(format!("{name} can't be {value}")) }
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Layer {
    /// Shared with your other machines if sync is on.
    Everywhere,
    ThisMachine,
}

pub fn settings_file(layer: Layer) -> PathBuf {
    keymap::folder().join(if layer == Layer::Everywhere { "settings.json" } else { "this-machine.json" })
}

pub fn new_settings_file(layer: Layer) -> String {
    let about = match layer {
        Layer::Everywhere => "// Your settings. Changes apply as soon as you save this file.\n",
        Layer::ThisMachine => "// Settings for this computer only. They win over settings.json and are never synced.\n",
    };
    let list: String = SETTINGS.iter().map(|(name, what)| format!("//   \"{name}\": {}   {what}\n", default_value(name))).collect();
    format!("{about}//\n{list}{{\n}}\n")
}

/// Reads one layer. Good settings are used even if others are wrong.
pub fn read_layer(text: &str) -> (BTreeMap<String, Value>, Vec<String>) {
    match jsonc::object(text) {
        Ok(object) => {
            let (mut good, mut problems) = (BTreeMap::new(), vec![]);
            for (name, value) in object {
                match check(&name, &value) {
                    Ok(()) => drop(good.insert(name, value)),
                    Err(problem) => problems.push(problem),
                }
            }
            (good, problems)
        }
        Err(problem) => (BTreeMap::new(), vec![problem]),
    }
}

/// Everything that's needed for drawing.
#[derive(Clone, Debug, PartialEq)]
pub struct Look {
    pub theme: Theme,
    pub font: gpui::SharedString,
    pub font_size: f32,
    /// In pixels.
    pub line_height: f32,
    pub gutter: f32,
    pub tab: String,
}

impl Look {
    fn new(values: &BTreeMap<String, Value>, theme: Theme) -> Self {
        let value = |name: &str| values.get(name).cloned().unwrap_or_else(|| default_value(name));
        let number = |name: &str| value(name).as_f64().unwrap_or(1.) as f32;
        let font_size = number("font_size");
        Look {
            theme,
            font: value("font_family").as_str().unwrap_or("Menlo").to_string().into(),
            font_size,
            // Whole pixels keep lines sharp.
            line_height: (font_size * number("line_height")).round().max(1.),
            gutter: (font_size * 5.4).round(),
            tab: " ".repeat(value("tab_size").as_u64().unwrap_or(4) as usize),
        }
    }
}

thread_local! {
    // Only the window's own thread draws.
    static LOOK: RefCell<Rc<Look>> = RefCell::new(Rc::new(Look::new(&BTreeMap::new(), Theme::night())));
}

pub fn look() -> Rc<Look> {
    LOOK.with(|look| look.borrow().clone())
}

/// The value of each setting that isn't a default, and the layer it comes from.
pub fn current_values() -> BTreeMap<String, (Value, Layer)> {
    let mut values = BTreeMap::new();
    for layer in [Layer::Everywhere, Layer::ThisMachine] {
        let text = crate::files::read_config(&settings_file(layer)).unwrap_or_default();
        values.extend(read_layer(&text).0.into_iter().map(|(name, value)| (name, (value, layer))));
    }
    values
}

/// What the settings files say.
pub struct Loaded {
    pub look: Look,
    /// As from `current_values`.
    pub values: BTreeMap<String, (Value, Layer)>,
    pub problems: Vec<String>,
}

/// Applies the settings files. Returns any problems found.
pub fn load() -> Vec<String> {
    let found = read();
    apply(found.look);
    found.problems
}

pub fn apply(look: Look) {
    LOOK.with(|now| *now.borrow_mut() = Rc::new(look));
}

/// Reads the settings files. Can take a while.
pub fn read() -> Loaded {
    let mut problems = vec![];
    for layer in [Layer::Everywhere, Layer::ThisMachine] {
        let file = settings_file(layer);
        let found = match crate::files::read_config(&file) {
            Ok(text) => read_layer(&text).1,
            Err(error) if error.kind() == std::io::ErrorKind::NotFound => vec![],
            Err(error) => vec![error.to_string()],
        };
        let name = file.file_name().unwrap_or_default().to_string_lossy().into_owned();
        problems.extend(found.into_iter().map(|problem| format!("{name}: {problem}")));
    }
    let found = current_values();
    let values: BTreeMap<String, Value> = found.iter().map(|(name, (value, _))| (name.clone(), value.clone())).collect();
    let name = values.get("theme").and_then(Value::as_str).unwrap_or("Night").to_string();
    let theme = built_in(&name).map(Ok).unwrap_or_else(|| {
        let file = theme_file(&name).ok().flatten().ok_or("it isn't in the themes folder")?;
        parse_theme(&crate::files::read_config(&file).map_err(|error| error.to_string())?)
    });
    let theme = theme.unwrap_or_else(|problem| {
        problems.push(format!("theme \"{name}\": {problem}"));
        Theme::night()
    });
    Loaded { look: Look::new(&values, theme), values: found, problems }
}

/// Makes the parts that the system draws, such as dialogs and the window's edge, light or dark
/// like the theme, whatever the rest of the computer is set to.
pub fn match_window(cx: &gpui::App) {
    let light = is_light(look().theme.background);
    cx.set_window_appearance(Some(if light { gpui::WindowAppearance::Light } else { gpui::WindowAppearance::Dark }));
}

fn is_light(color: u32) -> bool {
    let [_, red, green, blue] = color.to_be_bytes().map(u32::from);
    red * 299 + green * 587 + blue * 114 > 127_500
}

/// Changes one setting in its file. `None` goes back to the layer below. Returns what's in the
/// file now.
pub fn change(name: &str, value: Option<&Value>, layer: Layer) -> Result<(String, crate::files::Stamp), String> {
    let path = settings_file(layer);
    let explain = |error: std::io::Error| format!("Couldn't change your settings: {error}");
    let before = crate::files::stamp(&path);
    let text = match crate::files::read_config(&path) {
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => String::new(),
        text => text.map_err(explain)?,
    };
    let text = if text.trim().is_empty() { new_settings_file(layer) } else { text };
    jsonc::object(&text).map_err(|problem| format!("Your settings file has a mistake, so it can't be changed here: {problem}"))?;
    std::fs::create_dir_all(keymap::folder()).map_err(explain)?;
    let text = jsonc::set(&text, name, value);
    jsonc::object(&text).map_err(|_| "That didn't work, so your settings file wasn't changed")?;
    let stamp = crate::files::write(&path, before, std::iter::once(text.as_str())).map_err(explain)?;
    Ok((text, stamp))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn settings_are_checked_one_by_one() {
        let (good, problems) = read_layer("{ \"font_size\": 18, // big\n \"tab_size\": 0, \"theme\": \"../x\", \"nope\": 1, \"line_height\": 2 }");
        assert_eq!(good.keys().collect::<Vec<_>>(), ["font_size", "line_height"]);
        assert_eq!(problems.len(), 3, "{problems:?}");
        for layer in [Layer::Everywhere, Layer::ThisMachine] { assert_eq!(read_layer(&new_settings_file(layer)), (BTreeMap::new(), vec![])); }
        for (name, _) in SETTINGS { check(name, &default_value(name)).unwrap(); }
    }

    #[test]
    fn themes_round_trip_and_explain_mistakes() {
        for name in BUILT_IN {
            let theme = built_in(name).unwrap();
            assert_eq!(parse_theme(&write_theme(&theme)), Ok(theme));
        }
        let theme = parse_theme(r##"{ "based_on": "Paper", "colors": { "type": "#ff0000" } }"##).unwrap();
        assert_eq!((theme.r#type, theme.background), (0xff0000, Theme::paper().background));
        for bad in [r##"{ "colors": { "text": "red" } }"##, r##"{ "colors": { "nope": "#ffffff" } }"##, r##"{ "based_on": "x" }"##, "{"] {
            assert!(parse_theme(bad).is_err(), "{bad}");
        }
        for bad in ["", "../x", "a/b", ".hidden", " a", "night", "a.b"] { assert!(!is_theme_name(bad), "{bad:?}"); }
    }

    /// Text must be readable on every background it's drawn on.
    #[test]
    fn themes_are_light_or_dark() {
        let light = BUILT_IN.map(|name| is_light(built_in(name).unwrap().background));
        assert_eq!(light, [false, true, false]);
    }

    #[test]
    fn built_in_themes_have_enough_contrast() {
        let light = |color: u32| {
            let part = |shift: u32| { let c = ((color >> shift) & 255) as f64 / 255.; if c <= 0.04045 { c / 12.92 } else { ((c + 0.055) / 1.055).powf(2.4) } };
            0.2126 * part(16) + 0.7152 * part(8) + 0.0722 * part(0)
        };
        for name in BUILT_IN {
            let theme = built_in(name).unwrap();
            for (part, color) in theme.all() {
                if ["background", "panel", "selected", "found"].contains(&part) { continue; }
                let (a, b) = (light(color), light(theme.background));
                let contrast = (a.max(b) + 0.05) / (a.min(b) + 0.05);
                assert!(contrast >= 4., "{name}: {part} has a contrast of only {contrast:.1}");
            }
        }
    }
}
