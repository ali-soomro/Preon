//! Syntax colours. Parsing runs in the background; colouring only looks at what's visible.

use editor_core::{Change, Rope};
use std::{collections::HashSet, ops::Range, path::Path, sync::OnceLock};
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

    /// Whether this is all of some Python code, and not the start of something that goes on, such as
    /// a string.
    pub fn python_is_whole(text: &str) -> bool {
        let tree = Grammar::for_path(Path::new("a.py")).unwrap().parse(&Rope::from_str(text), None);
        tree.is_some_and(|tree| !tree.root_node().has_error())
    }

    /// What a Python file gives a name to, outside of its functions and classes. `*` is for
    /// importing everything. With what's imported by that name, such as `math.inf`, or nothing if
    /// it's something new.
    pub fn python_names(text: &str) -> HashSet<(String, String)> {
        let grammar = Grammar::for_path(Path::new("a.py")).unwrap();
        let (text, mut names) = (Rope::from_str(text), HashSet::new());
        let Some(tree) = grammar.parse(&text, None) else { return names };
        let read = |node: tree_sitter::Node| text.get_byte_slice(node.byte_range()).map(|part| part.to_string()).unwrap_or_default();
        // The parts of the file, and whether what they mention gets its name there.
        let mut waiting = vec![(tree.root_node(), false)];
        while let Some((node, named)) = waiting.pop() {
            let part = |name: &str| node.child_by_field_name(name).map(|node| node.id());
            // Which of its parts name something, and which of them count at all.
            let (names_it, inside): (Vec<Option<usize>>, bool) = match node.kind() {
                "identifier" if named => {
                    names.insert((read(node), String::new()));
                    continue;
                }
                "function_definition" | "class_definition" => (vec![part("name")], false),
                "lambda" | "attribute" | "subscript" => continue,
                "assignment" | "augmented_assignment" | "for_statement" => (vec![part("left")], true),
                "named_expression" => (vec![part("name")], true),
                "import_statement" | "import_from_statement" => {
                    let from = node.child_by_field_name("module_name").map(|module| read(module) + ".");
                    let mut cursor = node.walk();
                    for name in node.children_by_field_name("name", &mut cursor) {
                        let what = name.child_by_field_name("name").map_or_else(|| read(name), read);
                        let (name, what) = match (name.child_by_field_name("alias"), &from) {
                            (Some(alias), from) => (read(alias), from.clone().unwrap_or_default() + &what),
                            (None, Some(from)) => (what.clone(), format!("{from}{what}")),
                            // `import a.b` only names `a`.
                            (None, None) => {
                                let first = what.split('.').next().unwrap_or("").trim().to_string();
                                (first.clone(), first)
                            }
                        };
                        names.insert((name, what));
                    }
                    let mut cursor = node.walk();
                    if node.children(&mut cursor).any(|part| part.kind() == "wildcard_import") {
                        names.insert(("*".into(), String::new()));
                    }
                    continue;
                }
                // Something that has a name already, or see below.
                "dotted_name" if !named => continue,
                "dotted_name" => (vec![node.child(0).map(|node| node.id())], false),
                // After `case`, a name by itself is a new one, but `a.b` and the `a` in `a()` aren't.
                "case_pattern" | "keyword_pattern" => {
                    let new = |part: &tree_sitter::Node| part.kind() == "dotted_name" && part.child_count() == 1;
                    ((0..node.child_count()).filter_map(|i| node.child(i as _)).filter(new).map(|part| Some(part.id())).collect(), true)
                }
                "splat_pattern" => (vec![node.named_child(0).map(|node| node.id())], false),
                "as_pattern" if node.child(0).is_some_and(|part| part.kind() == "case_pattern") => {
                    (vec![node.child(node.child_count().saturating_sub(1) as _).map(|node| node.id())], true)
                }
                "as_pattern_target" | "delete_statement" => {
                    waiting.extend((0..node.child_count()).filter_map(|i| node.child(i as _)).map(|part| (part, true)));
                    continue;
                }
                _ => (vec![], true),
            };
            for part in (0..node.child_count()).filter_map(|i| node.child(i as _)) {
                let names_it = names_it.contains(&Some(part.id()));
                if names_it || inside {
                    let pattern = matches!(node.kind(), "pattern_list" | "tuple_pattern" | "list_pattern" | "list_splat_pattern" | "expression_list" | "tuple" | "list" | "parenthesized_expression");
                    waiting.push((part, names_it || named && pattern));
                }
            }
        }
        names
    }

    /// The names that Python code uses from outside of it. Not those of attributes and arguments,
    /// which mean nothing outside of what they belong to.
    pub fn python_uses(text: &str) -> HashSet<String> {
        fn uses(node: tree_sitter::Node, text: &Rope) -> HashSet<String> {
            let read = |node: tree_sitter::Node| text.get_byte_slice(node.byte_range()).map(|name| name.to_string()).unwrap_or_default();
            if node.kind() == "identifier" {
                return HashSet::from([read(node)]);
            }
            let skipped = match node.kind() {
                "attribute" => node.child_by_field_name("attribute"),
                "keyword_argument" | "function_definition" | "class_definition" => node.child_by_field_name("name"),
                _ => None,
            };
            let parts = (0..node.child_count()).filter_map(|i| node.child(i as _)).filter(|part| Some(part.id()) != skipped.map(|part| part.id()));
            let mut found: HashSet<String> = parts.flat_map(|part| uses(part, text)).collect();
            if let Some(parameters) = node.child_by_field_name("parameters") {
                for parameter in (0..parameters.child_count()).filter_map(|i| parameters.child(i as _)) {
                    // With a default or a type, the name comes first.
                    let name = parameter.child_by_field_name("name").or_else(|| parameter.named_child(0)).unwrap_or(parameter);
                    found.remove(&read(name));
                }
            }
            found
        }
        let text = Rope::from_str(text);
        let tree = Grammar::for_path(Path::new("a.py")).unwrap().parse(&text, None);
        tree.map(|tree| uses(tree.root_node(), &text)).unwrap_or_default()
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
    fn uses_in_python() {
        let mut found: Vec<_> = Grammar::python_uses("\"\"\"list\"\"\"\n# set\ndef f(a, next, d=1, *e, g: int = 2):\n    assert all(x.sum(max=len(a)) for x in b), f'min {any(c)}', next, d, e, g\nh = lambda i: i\n").into_iter().collect();
        found.sort();
        assert_eq!(found, ["all", "any", "b", "c", "h", "int", "len", "x"]);
    }

    #[test]
    fn names_in_python() {
        for (code, expected) in [
            ("a = b = c", "a b"), ("a, (b, *c) = d, e", "a b c"), ("a: int = 1", "a"), ("a += b", "a"), ("a.b = c[d] = e", ""), ("[a, b] = c", "a b"),
            ("def a(b): c = 1", "a"), ("async def a(): pass", "a"), ("@b\ndef a(): pass", "a"), ("class A(B):\n    c = 1", "A"),
            ("import a.b, c as d", "a d"), ("from a import b as c, d", "c d"), ("from a import (\n    b,\n    c as d,\n)", "b d"), ("from a import *", "*"),
            ("if x:\n    a = 1\nelse:\n    import b", "a b"), ("for a, b in c: d = 1", "a b d"), ("with x as a, y as (b, c): pass", "a b c"),
            ("try: pass\nexcept E as a: pass", "a"), ("del a, b", "a b"), ("print(a := 1)", "a"), ("x == a\nf(a=1)\n# b = 1", ""),
            ("a = [b for b in c]; d = lambda e: e", "a d"), ("s = \"\"\"\na = 1\n\"\"\"", "s"), ("a = \\\n    1", "a"), ("", ""),
            ("match x:\n    case A(b=B(val=3), c=d, e=f.g): pass", "d"), ("match x:\n    case [a, *b]: pass\n    case {'k': c, **d}: pass", "a b c d"),
            ("match x:\n    case E() as f: pass\n    case (3 | 4) as g: pass", "f g"), ("match x:\n    case k.v: y = 1\n    case _: pass\n    case w: pass", "w y"),
            ("[a := b for b in c]", "a"),
        ] {
            let mut found: Vec<_> = Grammar::python_names(code).into_iter().map(|(name, _)| name).collect();
            found.sort();
            assert_eq!(found.join(" "), expected, "{code}");
        }
        let from = |code: &str| {
            let mut found: Vec<_> = Grammar::python_names(code).into_iter().map(|(name, what)| format!("{name}={what}")).collect();
            found.sort();
            found.join(" ")
        };
        assert_eq!(from("import a.b, c.d as e\nfrom f.g import h, i as j\nfrom . import k\nl = 1"), "a=a e=c.d h=f.g.h j=f.g.i k=..k l=");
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
