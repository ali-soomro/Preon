//! Finding and replacing text. Slow on big files, so it's only run in the background.

use editor_core::{Edit, Rope};
use regex::{Captures, Regex, RegexBuilder};
use std::{ops::Range, sync::LazyLock};

/// More than this isn't useful to step through, and replacing them all would freeze the editor.
pub const MAX_MATCHES: usize = 100_000;
/// Bigger files are searched for plain text in blocks of whole lines, to save memory. Patterns
/// always see the whole file, because they can depend on any part of it.
const WHOLE_BYTES: usize = 64 << 20;
const BLOCK_BYTES: usize = 4 << 20;

#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct Search {
    pub query: String,
    pub case: bool,
    pub word: bool,
    pub regex: bool,
}

pub struct Matches {
    pub ranges: Vec<Range<usize>>,
    /// Whether it stopped early at `MAX_MATCHES`.
    pub capped: bool,
}

impl Search {
    fn compile(&self) -> Result<Regex, String> {
        let mut pattern = if self.regex { self.query.clone() } else { regex::escape(&self.query) };
        if self.word {
            // An end is only wrong inside a word. It can also be at a symbol, as in C++ or sum(.
            pattern = format!(r"(?:\b|\b{{start-half}})(?:{pattern})(?:\b|\b{{end-half}})");
        }
        let built = RegexBuilder::new(&pattern).case_insensitive(!self.case).multi_line(true).crlf(true).build();
        built.map_err(|error| match error {
            regex::Error::CompiledTooBig(_) => "That pattern is too big".into(),
            // The last line says what's wrong. The ones before draw a picture of where.
            error => error.to_string().lines().last().unwrap_or("Invalid pattern").trim_start_matches("error: ").to_string(),
        })
    }

    pub fn find(&self, text: &Rope) -> Result<Matches, String> {
        let regex = self.compile()?;
        let mut ranges = vec![];
        let capped = !blocks(text, self.regex, |start, block| {
            for found in regex.find_iter(block).filter(|found| !found.is_empty()) {
                if ranges.len() == MAX_MATCHES {
                    return false;
                }
                ranges.push(start + found.start()..start + found.end());
            }
            true
        });
        Ok(Matches { ranges, capped })
    }

    /// The edits that replace every match, or only the one at `only`.
    pub fn replace(&self, text: &Rope, with: &str, only: Option<Range<usize>>) -> Result<Vec<Edit>, String> {
        let regex = self.compile()?;
        let with = &if self.regex { template(&regex, with)? } else { with.to_string() };
        let expand = |captures: &Captures| {
            if !self.regex {
                return with.to_string();
            }
            let mut out = String::new();
            captures.expand(with, &mut out);
            out
        };
        let mut edits = vec![];
        let complete = blocks(text, self.regex, |start, block| {
            for captures in regex.captures_iter(block) {
                let found = captures.get_match();
                let range = start + found.start()..start + found.end();
                if range.is_empty() || only.as_ref().is_some_and(|only| *only != range) {
                    continue;
                }
                if edits.len() == MAX_MATCHES {
                    return false;
                }
                edits.push(Edit { range, text: expand(&captures) });
            }
            true
        });
        if complete { Ok(edits) } else { Err(format!("There are more than {MAX_MATCHES} matches. Narrow the search first.")) }
    }
}

/// What `expand` needs to put in the groups that `with` names. It would take $1_a for a group called
/// 1_a, and leave out groups that don't exist.
fn template(regex: &Regex, with: &str) -> Result<String, String> {
    static GROUP: LazyLock<Regex> = LazyLock::new(|| Regex::new(r"\$(?:\$|\{([^}]*)\}|([0-9]+|[A-Za-z_][0-9A-Za-z_]*))").unwrap());
    let mut missing = None;
    let template = GROUP.replace_all(with, |found: &Captures| {
        let Some(name) = found.get(1).or(found.get(2)) else { return found[0].to_string() };
        let name = name.as_str();
        let exists = match name.parse::<usize>() {
            Ok(number) => number < regex.captures_len(),
            Err(_) => regex.capture_names().flatten().any(|other| other == name),
        };
        if !exists {
            missing.get_or_insert(name.to_string());
        }
        format!("${{{name}}}")
    });
    let template = template.into_owned();
    match missing {
        Some(name) => Err(format!("There's no group {name}. For a dollar sign, type $$")),
        None => Ok(template),
    }
}

/// Calls `visit` with each piece of the text and where it starts, until it returns false.
fn blocks(text: &Rope, whole: bool, mut visit: impl FnMut(usize, &str) -> bool) -> bool {
    if whole || text.len_bytes() <= WHOLE_BYTES {
        return visit(0, &text.to_string());
    }
    let mut start = 0;
    while start < text.len_bytes() {
        let line = text.byte_to_line((start + BLOCK_BYTES).min(text.len_bytes()));
        // At least one whole line, however long.
        let line = line.max(text.byte_to_line(start) + 1).min(text.len_lines());
        let end = if line == text.len_lines() || start + BLOCK_BYTES >= text.len_bytes() { text.len_bytes() } else { text.line_to_byte(line) };
        if !visit(start, &text.byte_slice(start..end).to_string()) {
            return false;
        }
        start = end;
    }
    true
}

#[cfg(test)]
mod tests {
    use super::*;

    fn found(search: Search, text: &str) -> Vec<&str> {
        search.find(&Rope::from_str(text)).unwrap().ranges.into_iter().map(|range| &text[range]).collect()
    }
    fn search(query: &str) -> Search {
        Search { query: query.into(), ..Default::default() }
    }
    fn replaced(search: Search, text: &str, with: &str) -> String {
        let mut document = editor_core::Document::new(text);
        document.edit(search.replace(&document.snapshot(), with, None).unwrap());
        document.slice(0..document.len())
    }

    #[test]
    fn options() {
        let text = "Foo food foo.\r\nÉté été 🙂 a.b axb";
        assert_eq!(found(search("foo"), text), ["Foo", "foo", "foo"]);
        assert_eq!(found(Search { case: true, ..search("foo") }, text), ["foo", "foo"]);
        assert_eq!(found(Search { word: true, ..search("foo") }, text), ["Foo", "foo"]);
        for (query, count) in [("c++", 4), ("foo()", 3), ("$x", 1), ("->", 2), ("é", 1)] {
            let text = "I like C++ a lot, c++. (c++) c++x; y = foo(); foo() foo()x echo $x $xy, a -> b a->b é été";
            assert_eq!(found(Search { word: true, ..search(query) }, text).len(), count, "{query}");
            assert_eq!(found(Search { word: true, regex: true, ..search(&regex::escape(query)) }, text).len(), count, "{query}");
        }
        // Only a word that goes on past an end is another one.
        for (query, text) in [
            ("sum(", "sum(nums) checksum(nums)"),
            ("std::", "std::vector<int> mystd::x"),
            ("self.", "self.x = myself.x"),
            ("nums[", "nums[i] + subnums[i]"),
            (".size", "v.size() v.sizes"),
        ] {
            assert_eq!(found(Search { word: true, ..search(query) }, text).len(), 1, "{query}");
            assert_eq!(found(Search { word: true, regex: true, ..search(&regex::escape(query)) }, text).len(), 1, "{query}");
        }
        assert_eq!(found(search("été"), text), ["Été", "été"]);
        assert_eq!(found(search("a.b"), text), ["a.b"]);
        assert_eq!(found(Search { regex: true, ..search("a.b") }, text), ["a.b", "axb"]);
        assert_eq!(found(Search { regex: true, ..search(r"foo\.$") }, text), ["foo."]);
        assert!(found(Search { regex: true, ..search("z*") }, text).is_empty());
        assert!(Search { regex: true, ..search("(") }.find(&Rope::new()).is_err());
    }

    #[test]
    fn replacing() {
        assert_eq!(replaced(search("a"), "aXa", "$1"), "$1X$1", "$ is only special in a pattern");
        assert_eq!(replaced(Search { regex: true, ..search(r"(\w+)=(\w+)") }, "a=b c=d", "$2=${1}!"), "b=a! d=c!");
        let named = |with: &str| replaced(Search { regex: true, ..search(r"(?<key>\w+)=(\w+)?") }, "a=b c=", with);
        assert_eq!(named("$1_old"), "a_old c_old", "the number ends before other letters");
        assert_eq!(named("<${key}$2>$"), "<ab>$ <c>$", "nothing for a group without a match");
        assert_eq!(named("$$1 $${1} $key"), "$1 ${1} a $1 ${1} c");
        for (with, name) in [("$5", "5"), ("$12", "12"), ("${1", ""), ("${3}", "3"), ("$1 $key_", "key_"), ("${}", "")] {
            let result = Search { regex: true, ..search(r"(?<key>\w+)=(\w+)?") }.replace(&Rope::from_str("a=b"), with, None);
            if with == "${1" {
                assert_eq!(result.unwrap()[0].text, "${1");
            } else {
                assert_eq!(result.unwrap_err(), format!("There's no group {name}. For a dollar sign, type $$"), "{with}");
            }
        }
        let text = Rope::from_str("x x x");
        assert_eq!(search("x").replace(&text, "y", Some(2..3)).unwrap(), [Edit { range: 2..3, text: "y".into() }]);
    }

    #[test]
    fn big_files_give_the_same_matches_in_blocks() {
        let line = "some ordinary text 漢字 on a line\n";
        let count = WHOLE_BYTES / line.len() + 2;
        let mut text = line.repeat(count);
        text.push_str("needle at the end");
        text.insert_str(line.len() * (count / 2), "needle\n");
        let rope = Rope::from_str(&text);
        let expected: Vec<_> = text.match_indices("needle").map(|(i, s)| i..i + s.len()).collect();
        let matches = search("needle").find(&rope).unwrap();
        assert_eq!(matches.ranges, expected);
        assert!(!matches.capped);
        let pattern = |query| Search { regex: true, ..search(query) }.find(&rope).unwrap().ranges.len();
        assert_eq!(pattern(r"\Asome"), 1);
        assert_eq!(pattern(r"line\nneedle\nsome"), 1);
        assert!(search("line").find(&rope).unwrap().capped);
        assert!(search("line").replace(&rope, "", None).is_err());
    }
}
