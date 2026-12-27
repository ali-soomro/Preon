//! Which language server handles which files.

use crate::{files::{self, Stamp}, goto};
use editor_lsp::FileChange;
use serde_json::{Value, json};
use std::{
    collections::{HashMap, HashSet},
    ffi::OsString,
    path::{Path, PathBuf},
};

pub struct Language {
    pub name: &'static str,
    extensions: &'static [&'static str],
    /// Files that mark the top folder of a project.
    roots: &'static [&'static str],
    program: &'static str,
    pub args: &'static [&'static str],
    pub install: &'static str,
    /// Formats standard input, for servers that can't format. Gets the file's path too.
    pub formatter: Option<(&'static str, &'static [&'static str])>,
}

static LANGUAGES: [Language; 2] = [
    Language {
        name: "C++",
        extensions: &["cpp", "cc", "cxx", "c", "h", "hpp", "hh", "hxx"],
        roots: &["compile_commands.json", "compile_flags.txt", ".clangd", "CMakeLists.txt"],
        program: "clangd",
        args: &[],
        install: "install Xcode's command line tools",
        formatter: None,
    },
    Language {
        name: "Python",
        extensions: &["py", "pyi"],
        roots: &["pyproject.toml", "setup.py", "setup.cfg", "requirements.txt", "pyrightconfig.json"],
        program: "pyright-langserver",
        args: &["--stdio"],
        install: "install Pyright",
        formatter: Some(("ruff", &["format", "--stdin-filename"])),
    },
];

pub fn for_path(path: &Path) -> Option<&'static Language> {
    let extension = path.extension()?.to_str()?.to_lowercase();
    LANGUAGES.iter().find(|language| language.extensions.contains(&extension.as_str()))
}

/// Where to look for tools: your PATH, the editor's own folder, then the usual places,
/// because apps opened from Finder don't get your shell's PATH.
pub fn search_path() -> OsString {
    let home = PathBuf::from(std::env::var_os("HOME").unwrap_or_default());
    let own = home.join(".local/share").join(crate::NAME).join("servers/node_modules/.bin");
    let usual = ["/opt/homebrew/bin", "/usr/local/bin", "/usr/bin", "/bin"].map(PathBuf::from);
    let path = std::env::var_os("PATH").unwrap_or_default();
    let folders = std::env::split_paths(&path).filter(|folder| folder.is_absolute()).chain([own]).chain(usual);
    std::env::join_paths(folders).unwrap_or(path.clone())
}

pub fn find(program: &str) -> Option<PathBuf> {
    std::env::split_paths(&search_path()).map(|folder| folder.join(program)).find(|program| program.is_file())
}

pub type Files = HashMap<PathBuf, Stamp>;

/// The files of a language in a folder, and what has changed since `before`. The folders in `open`
/// are never skipped.
pub fn look_at_files(name: &str, root: &Path, open: Vec<PathBuf>, before: Option<Files>) -> (Files, Vec<(PathBuf, FileChange)>) {
    let mut paths: HashSet<PathBuf> = goto::list(root, open, |path| for_path(path).is_some_and(|language| language.name == name)).into_iter().collect();
    // What isn't on the list may still be there.
    paths.extend(before.iter().flat_map(|before| before.keys().cloned()));
    let now: Files = paths.into_iter().filter_map(|path| Some((path.clone(), files::stamp(&path)?))).collect();
    let mut changes = vec![];
    if let Some(before) = before {
        changes.extend(now.iter().filter_map(|(path, stamp)| match before.get(path) {
            None => Some((path.clone(), FileChange::Added)),
            Some(old) => (old != stamp).then(|| (path.clone(), FileChange::Changed)),
        }));
        changes.extend(before.into_keys().filter(|path| !now.contains_key(path)).map(|path| (path, FileChange::Removed)));
    }
    (now, changes)
}

impl Language {
    pub fn id(&self, path: &Path) -> &'static str {
        match self.name {
            "Python" => "python",
            _ if path.extension().is_some_and(|extension| extension == "c") => "c",
            _ => "cpp",
        }
    }

    pub fn program(&self) -> Option<PathBuf> {
        find(self.program)
    }

    pub fn settings(&self) -> Value {
        json!({ "python": { "analysis": { "diagnosticMode": "openFilesOnly", "autoSearchPaths": true } } })
    }

    /// The nearest folder above the file that looks like a project, or the file's own folder.
    pub fn root(&self, path: &Path) -> PathBuf {
        let folder = path.parent().unwrap_or(Path::new("/"));
        let has = |folder: &Path, names: &[&str]| names.iter().any(|name| folder.join(name).exists());
        folder
            .ancestors()
            .find(|folder| has(folder, self.roots))
            .or_else(|| folder.ancestors().find(|folder| has(folder, &[".git"])))
            // Tests in a folder of their own are for what's next to that folder.
            .or_else(|| folder.parent().filter(|_| folder.ends_with("tests")))
            .unwrap_or(folder)
            .to_path_buf()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn tests_belong_to_the_folder_above_them() {
        let folder = std::env::temp_dir().join(format!("editor-roots-{}", std::process::id()));
        std::fs::create_dir_all(folder.join("project/tests")).unwrap();
        std::fs::create_dir_all(folder.join("practice/tests")).unwrap();
        std::fs::write(folder.join("project/tests/setup.py"), "").unwrap();
        let root = |file: &str| for_path(Path::new(file)).unwrap().root(&folder.join(file));
        assert_eq!(root("practice/a.py"), folder.join("practice"));
        assert_eq!(root("practice/tests/test_a.py"), folder.join("practice"));
        assert_eq!(root("practice/tests/test_a.cpp"), folder.join("practice"));
        assert_eq!(root("project/tests/test_a.py"), folder.join("project/tests"), "what marks a project comes first");
        std::fs::remove_dir_all(&folder).unwrap();
    }

    #[test]
    fn other_files_dont_keep_a_project_from_being_looked_at() {
        let root = std::env::temp_dir().join(format!("editor-many-{}", std::process::id()));
        let _ = std::fs::remove_dir_all(&root);
        std::fs::create_dir_all(root.join("app")).unwrap();
        (0..20_001).for_each(|i| drop(std::fs::File::create(root.join(format!("{i}.txt"))).unwrap()));
        let (before, _) = look_at_files("Python", &root, vec![], None);
        let new = root.join("app/helper.py");
        std::fs::write(&new, "").unwrap();
        assert_eq!(look_at_files("Python", &root, vec![], Some(before)).1, [(new, FileChange::Added)]);
        std::fs::remove_dir_all(&root).unwrap();
    }
}
