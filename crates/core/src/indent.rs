//! Indentation while you type.

use crate::{Document, Edit, Kind, Motion, Selection};
use std::ops::Range;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Indent {
    /// The same as the line above.
    Keep,
    Python,
    /// Languages with { }.
    Braces,
}

/// Further down a file than this, a new line only keeps the indentation. Reading everything above
/// would take too long, and without that, it can't know what's in a string.
const MAX_LINES: usize = 50_000;
const MAX_BYTES: usize = 500_000;
/// More cursors than this don't get brackets lined up.
const MAX_CURSORS: usize = 100;
/// More strings inside each other than this aren't followed to the next line.
const MAX_AROUND: usize = 3;
/// Spaces beyond this aren't indentation. With many cursors in them, repeating them for each would be
/// far too much text.
const MAX_INDENT: usize = 1000;
/// How many lines a value in a string can have.
const MAX_VALUE_LINES: usize = 100;

fn leading(line: &str) -> &str {
    &line[..line.len() - line.trim_start_matches([' ', '\t']).len()]
}

/// What the end of a line is inside of, if that goes on in the next one.
#[derive(Clone, Copy, PartialEq)]
enum Within {
    Code,
    /// Python's triple quotes, and whether it's one with { } for values.
    Quotes(char, bool, Around),
    /// /* */
    Comment,
    /// A // comment that a backslash continues in the next line.
    LineComment,
    /// An ordinary string that a backslash continues in the next line, whether it's one of
    /// Python's with { } for values, and whether another backslash comes just before that.
    Continued(char, bool, bool, Around),
    /// A value in one of Python's strings with { }, which can go on in the next line.
    Value(Around),
    /// C++'s R"name( )name", with the name and its length. It has 16 characters at most.
    Raw([u8; 16], usize),
}

/// A string with { } around a value: its quote and whether that's a triple one, and how many
/// brackets are open in the value, or `STYLE`.
type Outer = ((char, bool), i32);
/// The strings around a value, from the outside in. The number of them comes last.
type Around = ([Outer; MAX_AROUND], usize);
/// It has got to how the value should look, as in {x:.2f}, which is text again.
const STYLE: i32 = -1;
const NOTHING: Around = ([((' ', false), 0); MAX_AROUND], 0);

impl Within {
    fn around(&mut self) -> Option<&mut Around> {
        match self {
            Within::Quotes(.., around) | Within::Continued(.., around) | Within::Value(around) => Some(around),
            _ => None,
        }
    }

    /// Whether it's somewhere in a value.
    fn in_value(mut self) -> bool {
        self.around().is_some_and(|(_, count)| *count > 0)
    }
}

struct Line {
    /// How many brackets it opens and doesn't close.
    open: i32,
    /// How many it closes that were opened in lines above it.
    closed: i32,
    /// The last character that isn't a space or in a comment.
    last: Option<char>,
    /// Whether it ends in the middle of an ordinary string, also in a value that's part of one.
    in_string: bool,
    /// Whether it ends in such a value, which is code.
    in_value: bool,
    /// Whether a value in a string that goes on from the lines above ends in it.
    ends_value: bool,
    /// Whether it ends in a comment that goes on to the end of the line.
    in_comment: bool,
}

/// Reads a line that starts `within` something, which becomes what it ends in.
fn read(line: &str, language: Indent, within: &mut Within) -> Line {
    let mut found = Line { open: 0, closed: 0, last: None, in_string: false, in_value: false, ends_value: false, in_comment: false };
    let (mut quote, mut next, mut before) = (None, 0, ' ');
    // Whether the word that's being read is a number, such as 0xFF.
    let mut number: Option<bool> = None;
    // Whether the string it's in, or was in last, can have values in { }. And the strings around
    // the value that's being read.
    let (mut has_values, mut around) = (false, Vec::<Outer>::new());
    if let Some((strings, count)) = within.around() {
        around.extend(&strings[..*count]);
    }
    // How many values go on from the lines above.
    let above = around.len();
    // C++ takes out a backslash at the end of a line before anything else, even in the middle of
    // an escape such as \n.
    let joined = language == Indent::Braces && joins_next(line);
    let line = if joined { line.trim_end_matches([' ', '\t']).strip_suffix('\\').unwrap_or(line) } else { line };
    // Whether what comes next is part of an escape.
    let mut escaped = false;
    if let Within::Continued(q, values, escape, _) = *within {
        (quote, has_values, escaped, *within) = (Some(q), values, escape, Within::Code);
        if let Some(c) = line.chars().next().filter(|_| escaped) {
            (next, escaped) = (c.len_utf8(), false);
        }
    }
    if let Within::Value(_) = *within {
        *within = Within::Code;
    }
    if *within == Within::LineComment {
        if !joined {
            *within = Within::Code;
        }
        found.in_comment = true;
        return found;
    }
    let mut continued = joined;
    for (at, c) in line.char_indices() {
        // Part of something that was already read.
        if at < next {
            continue;
        }
        let rest = &line[at..];
        let previous = std::mem::replace(&mut before, c);
        next = at + c.len_utf8();
        match *within {
            Within::Quotes(q, values, _) => {
                let style = around.last().is_some_and(|(_, open)| *open == STYLE);
                match c {
                    // A backslash can't stop a value from starting.
                    '\\' if values && rest[1..].starts_with('{') => {}
                    '\\' => next += rest.chars().nth(1).map_or(0, char::len_utf8),
                    _ if c == q && rest[1..].starts_with([q; 2].iter().collect::<String>().as_str()) => {
                        (*within, next, found.last) = (Within::Code, at + 3, Some(q));
                        if values && style {
                            around.pop();
                        }
                    }
                    '}' if values && style => {
                        around.pop();
                        found.ends_value |= around.len() < above;
                    }
                    '{' if values && rest.starts_with("{{") => next += 1,
                    '{' if values => {
                        around.push(((q, true), 0));
                        *within = Within::Code;
                    }
                    _ => {}
                }
                continue;
            }
            Within::Comment => {
                if rest.starts_with("*/") {
                    (*within, next) = (Within::Code, at + 2);
                }
                continue;
            }
            Within::Raw(name, length) => {
                if let Some(after) = rest.strip_prefix(')') {
                    if after.as_bytes().starts_with(&name[..length]) && after.as_bytes().get(length) == Some(&b'"') {
                        (*within, next, found.last) = (Within::Code, at + length + 2, Some('"'));
                    }
                }
                continue;
            }
            Within::Code | Within::Continued(..) | Within::Value(..) | Within::LineComment => {}
        }
        // As in 1'000'000 and 0xFF'FF.
        let separator = c == '\'' && quote.is_none() && language == Indent::Braces && number == Some(true);
        if !separator {
            let in_word = c.is_ascii_alphanumeric() || c == '_';
            number = in_word.then(|| number.unwrap_or(c.is_ascii_digit()));
        }
        match (quote, c) {
            _ if separator => {}
            (Some(_), '\\') if has_values && rest[1..].starts_with('{') => {}
            (Some(_), '\\') => {
                if rest.len() == 1 {
                    // In Python, this is what continues it.
                    (continued, escaped) = (true, joined);
                }
                next += rest.chars().nth(1).map_or(0, char::len_utf8);
            }
            (Some(q), c) if c == q => {
                quote = None;
                // Not finished, but this ends it anyway.
                if has_values && around.last().is_some_and(|(_, open)| *open == STYLE) {
                    around.pop();
                }
            }
            (Some(_), '}') if has_values && around.last().is_some_and(|(_, open)| *open == STYLE) => {
                around.pop();
                found.ends_value |= around.len() < above;
            }
            (Some(_), '{') if has_values && rest.starts_with("{{") => next += 1,
            (Some(q), '{') if has_values => {
                around.push(((q, false), 0));
                quote = None;
            }
            (Some(_), _) => {}
            (None, '"') if language == Indent::Braces && previous == 'R' && raw_name(&rest[1..]).is_some() => {
                let (name, length) = raw_name(&rest[1..]).unwrap();
                (*within, next) = (Within::Raw(name, length), at + length + 2);
            }
            (None, '"' | '\'') => {
                if language == Indent::Python && rest[1..].starts_with([c; 2].iter().collect::<String>().as_str()) {
                    (*within, next) = (Within::Quotes(c, can_have_values(&line[..at]), NOTHING), at + 3);
                } else {
                    quote = Some(c);
                    has_values = language == Indent::Python && can_have_values(&line[..at]);
                }
            }
            (None, '}' | ':') if around.last().is_some_and(|(_, open)| *open == 0) => {
                // Back in the string.
                let ((q, triple), _) = around.pop().unwrap();
                if c == ':' {
                    around.push(((q, triple), STYLE));
                    found.ends_value |= around.len() <= above;
                } else {
                    found.ends_value |= around.len() < above;
                }
                if triple {
                    *within = Within::Quotes(q, true, NOTHING);
                    continue;
                }
                (quote, has_values) = (Some(q), true);
            }
            (None, '(' | '[' | '{' | ')' | ']' | '}') if !around.is_empty() => {
                around.last_mut().unwrap().1 += if matches!(c, '(' | '[' | '{') { 1 } else { -1 };
            }
            (None, '#') if language == Indent::Python => {
                found.in_comment = true;
                break;
            }
            (None, '/') if language == Indent::Braces && rest.starts_with("//") => {
                found.in_comment = true;
                if joined {
                    *within = Within::LineComment;
                }
                break;
            }
            (None, '/') if language == Indent::Braces && rest.starts_with("/*") => {
                (*within, next) = (Within::Comment, at + 2);
                continue;
            }
            (None, '(' | '[' | '{') => found.open += 1,
            (None, ')' | ']' | '}') => {
                found.open -= 1;
                found.closed = found.closed.max(-found.open);
            }
            _ => {}
        }
        if !c.is_whitespace() {
            found.last = Some(c);
        }
    }
    found.in_string = quote.is_some() || !around.is_empty();
    found.in_value = quote.is_none() && !around.is_empty() && *within == Within::Code;
    if let Some(q) = quote.filter(|_| continued) {
        *within = Within::Continued(q, has_values, escaped, NOTHING);
    }
    if (1..=MAX_AROUND).contains(&around.len()) {
        if quote.is_none() && *within == Within::Code {
            *within = Within::Value(NOTHING);
        }
        if let Some((strings, count)) = within.around() {
            strings[..around.len()].copy_from_slice(&around);
            *count = around.len();
        }
    }
    found
}

/// Whether C++ joins the next line to this one. Spaces after the backslash don't matter.
fn joins_next(line: &str) -> bool {
    line.trim_end_matches([' ', '\t']).ends_with('\\')
}

/// Whether what's before a quote makes it a string with values, as in f"{x}".
fn can_have_values(before: &str) -> bool {
    let prefix = &before[before.trim_end_matches(|c: char| c.is_alphanumeric() || c == '_').len()..];
    prefix.len() <= 2 && prefix.contains(['f', 'F', 't', 'T']) && prefix.chars().all(|c| "rRfFtT".contains(c))
}

/// The name in R"name(, from just after the quote.
fn raw_name(rest: &str) -> Option<([u8; 16], usize)> {
    let length = rest.bytes().take(17).take_while(|c| !b" )\\".contains(c)).position(|c| c == b'(')?;
    let mut name = [0; 16];
    name[..length].copy_from_slice(&rest.as_bytes()[..length]);
    Some((name, length))
}

fn first_word(line: &str) -> &str {
    let line = line.trim_start();
    &line[..line.find(|c: char| !c.is_alphanumeric() && c != '_').unwrap_or(line.len())]
}

impl Document {
    fn line_text(&self, line: usize) -> String {
        self.slice(self.line_start(line)..self.line_end(line))
    }

    /// The start of some text, up to the first character that isn't a space.
    fn beginning(&self, range: Range<usize>) -> String {
        let mut found = false;
        let start = self.text.byte_slice(range).chars().take_while(|c| !std::mem::replace(&mut found, !c.is_whitespace()));
        start.take(MAX_INDENT).collect()
    }

    /// What each line up to the one with `at` starts within. `None` if there's too much text before
    /// `at` to look through while typing.
    fn withins(&self, at: usize, language: Indent) -> Option<Vec<Within>> {
        let last = self.line_of(at);
        if language == Indent::Keep || last > MAX_LINES || at > MAX_BYTES {
            return None;
        }
        let (mut now, mut found) = (Within::Code, vec![Within::Code]);
        for line in 0..last {
            let before = now;
            read(&self.line_text(line), language, &mut now);
            if now.in_value() && !before.in_value() && !self.is_finished(line + 1, now) {
                let outer = now.around().map(|(strings, _)| strings[0]);
                now = match (now, outer) {
                    // Triple quotes go on anyway.
                    (_, Some(((q, true), _))) => Within::Quotes(q, true, NOTHING),
                    (Within::Quotes(q, values, _), _) => Within::Quotes(q, values, NOTHING),
                    (Within::Continued(q, values, escaped, _), _) => Within::Continued(q, values, escaped, NOTHING),
                    _ => Within::Code,
                };
            }
            found.push(now);
        }
        Some(found)
    }

    /// Whether a value that goes on from this line in a string has an end. If not, the string just
    /// isn't finished yet, and the lines below have nothing to do with it.
    fn is_finished(&self, line: usize, mut within: Within) -> bool {
        let end = self.line_count().min(line + MAX_VALUE_LINES);
        for line in line..end {
            let read = read(&self.line_text(line), Indent::Python, &mut within);
            // The string itself may not be finished yet.
            if read.ends_value || !within.in_value() {
                return read.ends_value || !read.in_string || within != Within::Code;
            }
        }
        // In triple quotes, it can still get one if there's nothing else after it.
        let triple = within.around().is_some_and(|(strings, _)| strings[0].0.1);
        triple && end == self.line_count() && matches!(within, Within::Value(_))
    }

    /// Whether something typed here is part of a string or a comment, also if that isn't closed
    /// yet. `None` if it can't know, because it doesn't know the language or can't look at
    /// everything that's above.
    pub fn is_in_text(&self, at: usize, language: Indent) -> Option<bool> {
        let found = self.withins(at, language)?;
        let mut within = found[found.len() - 1];
        let read = read(&self.slice(self.line_start(found.len() - 1)..at), language, &mut within);
        Some(read.in_comment || !read.in_value && (read.in_string || within != Within::Code))
    }

    /// Starts a new line with the indentation that the code asks for. `unit` is one step.
    pub fn newline_as(&mut self, language: Indent, unit: &str) {
        let mut edits = vec![];
        // How far each cursor ends up before the end of its new text.
        let mut back = vec![];
        let last = self.selections()[self.selections().len() - 1].range().start;
        // With many cursors in a long line, that line would be read again for each of them.
        let before = |selection: &Selection| self.point(selection.range().start).1;
        let much = self.selections().iter().map(before).sum::<usize>() > MAX_BYTES;
        let withins = if much { None } else { self.withins(last, language) };
        // What comes after the spaces to the right of the cursor before. Others can be in the same ones.
        let mut next = None;
        for selection in self.selections() {
            let range = selection.range();
            let line = self.line_of(range.start);
            let start = self.line_start(line);
            let head = start..range.start;
            let head = if withins.is_some() { self.slice(head) } else { self.beginning(head) };
            // A cursor can be inside a Windows line ending, past the end of the line.
            let line_end = self.line_end(self.line_of(range.end)).max(range.end);
            let after_spaces = next.filter(|next| *next >= range.end).unwrap_or_else(|| {
                let spaces = self.text.byte_slice(range.end..line_end).chars().take_while(|c| c.is_whitespace());
                range.end + spaces.map(char::len_utf8).sum::<usize>()
            });
            next = Some(after_spaces);
            let ending = self.line_ending(line);
            // Inside a long string or comment, it's text and not code.
            let mut within = withins.as_ref().map_or(Within::Comment, |found| found[line]);
            let starts_in_code = within == Within::Code;
            let Line { open, closed, last, .. } = read(&head, language, &mut within);
            // A line that closes brackets from above belongs to the line that opened them, unless
            // others from there are still open.
            let above = withins.as_ref().filter(|_| closed > 0 && within == Within::Code);
            let base = above.and_then(|found| self.indent_of_opener(&found[..=line], language, closed));
            let base = base.filter(|(_, open)| *open == closed).map(|(indent, _)| indent);
            let base = base.unwrap_or_else(|| leading(&head).to_string());
            let base = base.as_str();
            let word = if starts_in_code { first_word(&head) } else { "" };
            let mut indent = base.to_string();
            let mut after = String::new();
            let mut from = range.start;
            if head.len() == range.start - start && head.trim().is_empty() {
                // Don't leave spaces behind on an empty line, unless they're part of a string, or
                // could be.
                let free = edits.last().is_none_or(|edit: &Edit| edit.range.end <= start);
                if range.is_empty() && range.end == line_end && free && (language == Indent::Keep || within == Within::Code) {
                    from = start;
                }
            } else if language != Indent::Keep && within == Within::Code {
                let closing = match last {
                    Some('(') => Some(')'),
                    Some('[') => Some(']'),
                    Some('{') => Some('}'),
                    _ => None,
                };
                let label = ["case", "default", "public", "private", "protected"].contains(&word);
                if let Some(closing) = closing {
                    indent += unit;
                    if self.text.byte_slice(after_spaces..line_end).chars().next() == Some(closing) {
                        after = format!("{ending}{base}");
                    }
                } else if last == Some(':') && open <= 0 && (language == Indent::Python || label) {
                    indent += unit;
                } else if language == Indent::Python
                    && open <= 0
                    && after_spaces == line_end
                    && ["return", "pass", "break", "continue", "raise"].contains(&word)
                {
                    // Nothing after these can run, so the block is over.
                    indent = base.strip_suffix(unit).unwrap_or("").to_string();
                }
            }
            back.push(after.len());
            edits.push(Edit { range: from..range.end, text: format!("{ending}{indent}{after}") });
        }
        self.type_edits(edits, back, Kind::Other);
    }

    /// Types a closing bracket, or the colon of an `else`, lining it up with where its block
    /// started. Returns false if there's nothing to line up, so it can be typed as usual.
    pub fn type_aligned(&mut self, typed: &str, language: Indent) -> bool {
        let closes = matches!(typed, ")" | "]" | "}");
        let cursors = self.selections();
        if !(closes || typed == ":" && language == Indent::Python) || cursors.len() > MAX_CURSORS || cursors.iter().any(|cursor| !cursor.is_empty()) {
            return false;
        }
        let lines: Vec<usize> = cursors.iter().map(|cursor| self.line_of(cursor.head)).collect();
        if lines.windows(2).any(|pair| pair[0] == pair[1]) {
            return false;
        }
        let Some(withins) = self.withins(cursors[cursors.len() - 1].head, language) else { return false };
        let mut aligned = false;
        let mut edits = vec![];
        for (cursor, line) in cursors.iter().zip(lines) {
            let (at, start) = (cursor.head, self.line_start(line));
            let head = self.slice(start..at);
            let above = &withins[..=line];
            let indent = if above.last() != Some(&Within::Code) {
                None
            } else if closes {
                if head.trim().is_empty() { self.indent_of_opener(above, language, 1).map(|(indent, _)| indent) } else { None }
            } else {
                self.indent_of_block(above, &head)
            };
            edits.push(match indent.filter(|indent| indent != leading(&head)) {
                Some(indent) => {
                    aligned = true;
                    Edit { range: start..at, text: format!("{indent}{}{typed}", head.trim_start_matches([' ', '\t'])) }
                }
                None => Edit { range: at..at, text: typed.into() },
            });
        }
        if aligned {
            let back = vec![0; edits.len()];
            self.type_edits(edits, back, Kind::Other);
        }
        aligned
    }

    /// The indentation of the line with the bracket that's still open, or with the first of
    /// `count` of them, and how many are open in all from there. `withins` is what the lines start
    /// within, and the last of them has the cursor.
    fn indent_of_opener(&self, withins: &[Within], language: Indent, count: i32) -> Option<(String, i32)> {
        let mut open = 0;
        for (i, within) in withins[..withins.len() - 1].iter().enumerate().rev() {
            let text = self.line_text(i);
            open += read(&text, language, &mut within.clone()).open;
            if open >= count {
                return Some((leading(&text).to_string(), open));
            }
        }
        None
    }

    /// The indentation of the `if`, `for` or `try` that an `else:` and the like belong to.
    fn indent_of_block(&self, withins: &[Within], head: &str) -> Option<String> {
        // What it can follow, and what has already ended a block so that it can't.
        let (starts, ends): (&[&str], &[&str]) = match first_word(head) {
            "else" => (&["if", "elif", "for", "while", "except"], &["else", "finally"]),
            "elif" => (&["if", "elif"], &["else"]),
            "except" => (&["try", "except"], &["else", "finally"]),
            "finally" => (&["try", "except"], &["finally"]),
            _ => return None,
        };
        // Inside brackets, as in a slice, or in a string, it isn't the end of a block.
        let mut within = Within::Code;
        let line = read(head, Indent::Python, &mut within);
        if line.open != 0 || line.in_string || within != Within::Code {
            return None;
        }
        let mut width = leading(head).len();
        // Whether the statement at this level already has its last part.
        let mut complete = false;
        // Whether another statement comes in between, so only blocks further out are left.
        let mut passed = false;
        for (i, _) in withins[..withins.len() - 1].iter().enumerate().rev().filter(|(_, within)| **within == Within::Code) {
            let text = self.line_text(i);
            let (indent, word, code) = (leading(&text), first_word(&text), text.trim_start());
            // The end of brackets that go over several lines belongs to the line that opened them.
            if code.is_empty() || code.starts_with(['#', ')', ']', '}']) || indent.len() > width || passed && indent.len() == width {
                continue;
            }
            if indent.len() < width {
                (width, complete, passed) = (indent.len(), false, false);
            }
            if ends.contains(&word) {
                complete = true;
            } else if starts.contains(&word) && !complete {
                return Some(indent.to_string());
            } else if !["elif", "else", "except", "finally"].contains(&word) {
                passed = true;
            }
        }
        None
    }

    /// Backspace in the indentation: removes a whole step. Returns false if that isn't where
    /// every cursor is.
    pub fn delete_indent(&mut self, unit: &str) -> bool {
        let step = unit.len();
        let mut edits = vec![];
        // Up to where it has looked. Many cursors can be in the same long line.
        let mut seen = 0;
        for selection in self.selections() {
            let at = selection.head;
            let start = self.line_start(self.line_of(at));
            if !selection.is_empty() || at == start || !self.slice(start.max(seen)..at).bytes().all(|c| c == b' ') || step < 2 {
                return false;
            }
            seen = at;
            let keep = (at - start - 1) / step * step;
            edits.push(Edit { range: start + keep..at, text: String::new() });
        }
        // Several cursors in one line's indentation are too odd to be clever about.
        if edits.windows(2).any(|pair| pair[0].range.end > pair[1].range.start) {
            return false;
        }
        self.edit_as(edits, Kind::Deleting);
        true
    }

    /// Applies one edit per cursor, and puts each cursor `back` bytes before the end of it.
    fn type_edits(&mut self, edits: Vec<Edit>, back: Vec<usize>, kind: Kind) {
        let mut shift = 0isize;
        let after: Vec<Selection> = edits
            .iter()
            .zip(back)
            .map(|(edit, back)| {
                let at = edit.range.start.strict_add_signed(shift) + edit.text.len() - back;
                shift += edit.text.len() as isize - edit.range.len() as isize;
                Selection::cursor(at)
            })
            .collect();
        self.edit_as(edits, kind);
        self.selections = after;
        self.normalize();
    }

    /// Deletes one character to the left, or a step of indentation.
    pub fn backspace(&mut self, unit: &str) {
        if !self.delete_indent(unit) {
            self.delete(Motion::Left);
        }
    }
}
