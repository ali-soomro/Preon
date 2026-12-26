//! Finding and replacing text. Slow on big files, so it's only run in the background.

use editor_core::{Edit, Rope};
use regex::{Captures, Regex, RegexBuilder};
use std::ops::Range;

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
            pattern = format!(r"\b(?:{pattern})\b");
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
