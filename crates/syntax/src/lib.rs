//! Syntax colours. Parsing runs in the background; colouring only looks at what's visible.

use editor_core::{Change, Rope};
use std::{ops::Range, path::Path, sync::OnceLock};
use tree_sitter::{InputEdit, Parser, Point, Query, QueryCursor, StreamingIterator, Tree};

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Style {
    Comment,
    Constant,
    Escape,
    Function,
    Keyword,
    Number,
    Operator,
    Property,
    String,
    Type,
}

/// Parsing anything bigger would use many times the file's size in memory.
pub const MAX_BYTES: usize = 10_000_000;

pub struct Grammar {
    language: tree_sitter::Language,
    query: Query,
    /// The style for each capture in the query.
    styles: Vec<Option<Style>>,
}

impl Grammar {
    fn new(language: tree_sitter::Language, query: &str) -> Self {
        let query = Query::new(&language, query).expect("the built-in queries are tested");
        let styles = query.capture_names().iter().map(|name| style(name)).collect();
        Grammar { language, query, styles }
    }

    pub fn for_path(path: &Path) -> Option<&'static Grammar> {
        static CPP: OnceLock<Grammar> = OnceLock::new();
        static PYTHON: OnceLock<Grammar> = OnceLock::new();
        static JSON: OnceLock<Grammar> = OnceLock::new();
        Some(match path.extension()?.to_str()?.to_lowercase().as_str() {
            "cpp" | "cc" | "cxx" | "c" | "h" | "hpp" | "hh" | "hxx" => {
                CPP.get_or_init(|| Grammar::new(tree_sitter_cpp::LANGUAGE.into(), include_str!("cpp.scm")))
            }
            "py" | "pyi" => PYTHON
                .get_or_init(|| Grammar::new(tree_sitter_python::LANGUAGE.into(), tree_sitter_python::HIGHLIGHTS_QUERY)),
            "json" => JSON.get_or_init(|| Grammar::new(tree_sitter_json::LANGUAGE.into(), include_str!("json.scm"))),
            _ => return None,
        })
    }

    /// Parses the text, reusing what it can from an earlier tree. Can take a while.
    pub fn parse(&self, text: &Rope, old: Option<&Tree>) -> Option<Tree> {
        let mut parser = Parser::new();
        parser.set_language(&self.language).ok()?;
        let mut read = |at: usize, _: Point| -> &[u8] {
            if at >= text.len_bytes() {
                return &[];
            }
            let (chunk, start, ..) = text.chunk_at_byte(at);
            &chunk.as_bytes()[at - start..]
        };
        parser.parse_with_options(&mut read, old, None)
    }

    /// The functions and classes in a file: their names and where they are.
    pub fn symbols(&self, tree: &Tree, text: &Rope) -> Vec<(String, usize)> {
        let (mut found, mut waiting) = (vec![], vec![tree.root_node()]);
        while let Some(node) = waiting.pop() {
            let name = match node.kind() {
                "class_definition" => node.child_by_field_name("name"),
                "class_specifier" | "struct_specifier" if node.child_by_field_name("body").is_some() => node.child_by_field_name("name"),
                // In C++ the name is inside pointers, references and parameters.
                "function_definition" => node.child_by_field_name("name").or_else(|| {
                    let mut inner = node.child_by_field_name("declarator")?;
                    loop {
                        inner = match inner.kind() {
                            "reference_declarator" => inner.named_child(0)?,
                            "function_declarator" | "pointer_declarator" => inner.child_by_field_name("declarator")?,
                            _ => return Some(inner),
                        }
                    }
                }),
                _ => None,
            };
            if let Some(name) = name
                && let Some(text) = text.get_byte_slice(name.byte_range())
            {
                found.push((text.to_string(), name.start_byte()));
            }
            for i in 0..node.child_count() {
                waiting.extend(node.child(i as _));
            }
        }
        found.sort_by_key(|(_, at)| *at);
        found
    }

    /// Styles for part of the text, in order and without overlaps.
    pub fn styles(&self, tree: &Tree, text: &Rope, range: Range<usize>) -> Vec<(Range<usize>, Style)> {
        let mut cursor = QueryCursor::new();
        cursor.set_byte_range(range.clone());
        // Keeps one frame fast even in very strange code.
        cursor.set_match_limit(256);
        // A tree that's waiting to be updated can disagree with the text about where characters end.
        let floor = |at: usize| text.char_to_byte(text.byte_to_char(at.min(text.len_bytes())));
        let read = |node: tree_sitter::Node| {
            let range = node.byte_range();
            text.byte_slice(floor(range.start)..floor(range.end)).chunks()
        };
        let mut found = vec![];
        let mut matches = cursor.matches(&self.query, tree.root_node(), read);
        while let Some(matched) = matches.next() {
            for capture in matched.captures() {
                let node = capture.node.byte_range();
                let part = floor(node.start.max(range.start))..floor(node.end.min(range.end));
                if range.start <= part.start && part.start < part.end {
                    found.push((node.len(), matched.pattern_index, part, self.styles[capture.index as usize]));
                }
            }
        }
        // Inner pieces go over outer ones, and later patterns over earlier ones.
        found.sort_by_key(|(length, pattern, ..)| (std::cmp::Reverse(*length), *pattern));
        let mut painted: Vec<Option<Style>> = vec![None; range.len()];
        for (_, _, part, style) in found {
            painted[part.start - range.start..part.end - range.start].fill(style);
        }
        let mut styles: Vec<(Range<usize>, Style)> = vec![];
        for (i, style) in painted.into_iter().enumerate() {
            let (at, Some(style)) = (range.start + i, style) else { continue };
            match styles.last_mut() {
                Some((last, same)) if last.end == at && *same == style => last.end += 1,
                _ => styles.push((at..at + 1, style)),
            }
        }
        styles
    }
}

/// Moves a tree along with an edit, so colours stay in place until the next parse is done.
pub fn follow(tree: &mut Tree, change: &Change) {
    let point = |(row, column)| Point { row, column };
    let bytes = &change.bytes;
    tree.edit(&InputEdit {
        start_byte: bytes.start,
        old_end_byte: bytes.old_end,
        new_end_byte: bytes.new_end,
        start_position: point(bytes.start_point),
        old_end_position: point(bytes.old_end_point),
        new_end_position: point(bytes.new_end_point),
    });
}

pub use tree_sitter::Tree as SyntaxTree;

fn style(capture: &str) -> Option<Style> {
    Some(match capture {
        "constructor" => Style::Type,
        "escape" | "embedded" | "punctuation.special" => Style::Escape,
        _ => match capture.split('.').next()? {
            "comment" => Style::Comment,
            "constant" | "boolean" => Style::Constant,
            "function" => Style::Function,
            "keyword" => Style::Keyword,
            "number" => Style::Number,
            "operator" => Style::Operator,
            "property" => Style::Property,
            "string" => Style::String,
            "type" => Style::Type,
            _ => return None,
        },
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use editor_core::{Document, Edit};

    fn all(name: &str, text: &str) -> Vec<(String, Style)> {
        let (grammar, text) = (Grammar::for_path(Path::new(name)).unwrap(), Rope::from_str(text));
        let tree = grammar.parse(&text, None).unwrap();
        let styles = grammar.styles(&tree, &text, 0..text.len_bytes());
        assert!(styles.windows(2).all(|pair| pair[0].0.end <= pair[1].0.start));
        styles.into_iter().map(|(range, style)| (text.byte_slice(range).to_string(), style)).collect()
    }

    fn has(styles: &[(String, Style)], text: &str, style: Style) {
        assert!(styles.contains(&(text.into(), style)), "{text} should be {style:?} in {styles:?}");
    }

    #[test]
    fn colours_each_language() {
        let cpp = all("a.cpp", "#include <map>\n// 漢字 🙂\nstatic const int count = 42;\nauto Shape::area(std::string s) { return this->size(\"a\\n\") + nullptr; }\n");
        for (text, style) in [("#include", Style::Keyword), ("<map>", Style::String), ("// 漢字 🙂", Style::Comment), ("static", Style::Keyword),
            ("const", Style::Keyword), ("int", Style::Type), ("42", Style::Number), ("area", Style::Function), ("string", Style::Type),
            ("return", Style::Keyword), ("this", Style::Constant), ("size", Style::Function), ("\\n", Style::Escape), ("nullptr", Style::Constant)] {
            has(&cpp, text, style);
        }
        let python = all("a.py", "# note\ndef area(p):\n    return len(\"é\") + 1.5 if p is None else p.width\n");
        for (text, style) in [("# note", Style::Comment), ("def", Style::Keyword), ("area", Style::Function), ("return", Style::Keyword),
            ("len", Style::Function), ("\"é\"", Style::String), ("1.5", Style::Number), ("None", Style::Constant), ("width", Style::Property)] {
            has(&python, text, style);
        }
        let json = all("a.json", "// note\n[{ \"keys\": \"cmd-d\", \"command\": null }]");
        for (text, style) in [("// note", Style::Comment), ("\"keys\"", Style::Property), ("\"cmd-d\"", Style::String), ("null", Style::Constant)] {
            has(&json, text, style);
        }
        assert!(Grammar::for_path(Path::new("a.txt")).is_none());
    }

    #[test]
    fn finds_functions_and_classes() {
        let names = |file: &str, text: &str| {
            let (grammar, text) = (Grammar::for_path(Path::new(file)).unwrap(), Rope::from_str(text));
            let tree = grammar.parse(&text, None).unwrap();
            grammar.symbols(&tree, &text).into_iter().map(|(name, _)| name).collect::<Vec<_>>()
        };
        assert_eq!(names("a.py", "class Solution:\n    def two_sum(self): pass\n\n@x\ndef test_a(): pass\n"), ["Solution", "two_sum", "test_a"]);
        assert_eq!(names("a.cpp", "struct Node { int x; int get() { return x; } };\nNode* find(Node* n) { return n; }\nint& S::at(int i) { }\nNode n;\nvoid test_a() {}\n"),
            ["Node", "get", "find", "S::at", "test_a"]);
    }

    #[test]
    fn a_tree_for_other_text_is_harmless() {
        for name in ["a.py", "a.cpp", "a.json"] {
            let grammar = Grammar::for_path(Path::new(name)).unwrap();
            let tree = grammar.parse(&Rope::from_str("x = len(yy) + \"zzz\" # note"), None).unwrap();
            for text in ["é漢🙂", "", "漢字漢字漢字漢字漢字漢字漢字"] {
                let text = Rope::from_str(text);
                for (range, _) in grammar.styles(&tree, &text, 0..text.len_bytes()) {
                    text.byte_slice(range);
                }
            }
        }
    }

    /// Every node with its place, so a tree with the right shape in the wrong place fails too.
    fn outline(tree: &Tree) -> Vec<(u16, Range<usize>, Point)> {
        let (mut nodes, mut waiting) = (vec![], vec![tree.root_node()]);
        while let Some(node) = waiting.pop() {
            nodes.push((node.kind_id(), node.byte_range(), node.start_position()));
            for i in 0..node.child_count() {
                waiting.extend(node.child(i as _));
            }
        }
        nodes
    }

    #[test]
    fn updating_after_edits_matches_parsing_from_scratch() {
        let grammar = Grammar::for_path(Path::new("a.cpp")).unwrap();
        let mut document = Document::new(&"int f(int a) { return a + 1; } // 漢字\n".repeat(60));
        let mut tree = grammar.parse(&document.snapshot(), None).unwrap();
        let mut random = 0x9E37_79B9_7F4A_7C15u64;
        let mut below = |n: usize| {
            random ^= random << 13;
            random ^= random >> 7;
            random ^= random << 17;
            (random % n as u64) as usize
        };
        let original = outline(&tree);
        for round in 0..1000 {
            let start = document.floor(below(document.len() + 1));
            let end = document.floor((start + below(9)).min(document.len())).max(start);
            let text = ["", "x", "\n", "\"", "/*", "*/", "{ 漢", "}\n\n"][below(8)];
            document.edit(vec![Edit { range: start..end, text: text.into() }]);
            for change in document.take_changes() {
                follow(&mut tree, &change);
            }
            let text = document.snapshot();
            // Colouring with the not-yet-updated tree must be safe too.
            grammar.styles(&tree, &text, 0..text.len_bytes().min(500));
            tree = grammar.parse(&text, Some(&tree)).unwrap();
            // Broken code may be understood differently after an update, but valid code may not.
            if round % 10 == 9 {
                while document.undo() {}
                for change in document.take_changes() {
                    follow(&mut tree, &change);
                }
                tree = grammar.parse(&document.snapshot(), Some(&tree)).unwrap();
                assert_eq!(outline(&tree), original);
            }
        }
    }
}
