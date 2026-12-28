//! The editing core: text, cursors and undo.
//!
//! Every change to the text goes through [`Document::edit`]. Offsets are UTF-8 bytes.

mod indent;

pub use indent::Indent;
pub use ropey::Rope;
use std::ops::Range;
use unicode_segmentation::{GraphemeCursor, GraphemeIncomplete, UnicodeSegmentation};

/// A cursor, or a selection from `anchor` to `head`. The cursor is drawn at `head`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Selection {
    pub anchor: usize,
    pub head: usize,
}

impl Selection {
    pub fn cursor(at: usize) -> Self {
        Selection { anchor: at, head: at }
    }
    pub fn range(&self) -> Range<usize> {
        self.anchor.min(self.head)..self.anchor.max(self.head)
    }
    pub fn is_empty(&self) -> bool {
        self.anchor == self.head
    }
}

/// Replace `range` with `text`.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Edit {
    pub range: Range<usize>,
    pub text: String,
}

/// A position as language servers count it: UTF-16 units within a line.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord)]
pub struct Position {
    pub line: usize,
    pub utf16: usize,
}

/// One change, to be sent to a language server. Apply them in order.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Change {
    pub start: Position,
    pub end: Position,
    pub text: String,
    /// The same change in bytes, for the syntax tree.
    pub bytes: ByteChange,
}

/// Offsets, and (line, byte column) points, of a change.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct ByteChange {
    pub start: usize,
    pub old_end: usize,
    pub new_end: usize,
    pub start_point: (usize, usize),
    pub old_end_point: (usize, usize),
    pub new_end_point: (usize, usize),
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Motion {
    Left,
    Right,
    Up,
    Down,
    WordLeft,
    WordRight,
    LineStart,
    LineEnd,
    DocumentStart,
    DocumentEnd,
    Rows(isize),
}

#[derive(Clone, Copy, PartialEq, Eq)]
enum Kind {
    Typing,
    Deleting,
    /// Characters that aren't finished, such as an accent that waits for its letter.
    Composing,
    Other,
}

struct Step {
    /// In coordinates of the text after the step.
    undo: Vec<Edit>,
    before: Vec<Selection>,
    after: Vec<Selection>,
    kind: Kind,
}

/// Steps that are undone together.
struct Group {
    steps: Vec<Step>,
    /// The state that undoing (or redoing) this group leads to.
    leads_to: u64,
}

pub struct Document {
    text: Rope,
    /// Sorted and never overlapping. There is always at least one.
    selections: Vec<Selection>,
    /// The column that up and down try to keep, in graphemes, for each selection.
    goals: Vec<Option<usize>>,
    /// The head of the selection that was just added to others.
    added: Option<usize>,
    /// Whether the selections are words that a cursor was in, so ⌘D goes on with whole words.
    words: bool,
    version: u64,
    undo: Vec<Group>,
    redo: Vec<Group>,
    /// Whether the next edit may join the current undo group.
    group_open: bool,
    /// Whether the next edit belongs to the characters that were being composed.
    composed: bool,
    /// The state and the cursors when a save ended the typing that was going on.
    interrupted: (u64, Vec<Selection>),
    /// Identifies the current text. Undo returns to earlier states; every edit makes a new one.
    state: u64,
    newest_state: u64,
    /// The state that's on disk.
    saved: u64,
    changes: Vec<Change>,
    /// Ranges that move with the text, such as underlined errors.
    marks: Vec<Range<usize>>,
}

impl Document {
    pub fn new(text: &str) -> Self {
        Document {
            text: Rope::from_str(text),
            selections: vec![Selection::cursor(0)],
            goals: vec![None],
            added: None,
            words: false,
            version: 0,
            undo: vec![],
            redo: vec![],
            group_open: false,
            composed: false,
            interrupted: Default::default(),
            state: 0,
            newest_state: 0,
            saved: 0,
            changes: vec![],
            marks: vec![],
        }
    }

    pub fn marks(&self) -> &[Range<usize>] {
        &self.marks
    }
    pub fn set_marks(&mut self, marks: Vec<Range<usize>>) {
        self.marks = marks;
    }

    /// Text from an earlier run that isn't in any file yet.
    pub fn unsaved(text: Rope) -> Self {
        // No edit or undo can ever lead to this state.
        Document { text, saved: u64::MAX, ..Document::new("") }
    }

    // ---- Reading ----

    /// A cheap copy, safe to hand to background work.
    pub fn snapshot(&self) -> Rope {
        self.text.clone()
    }
    pub fn version(&self) -> u64 {
        self.version
    }
    pub fn len(&self) -> usize {
        self.text.len_bytes()
    }
    pub fn is_empty(&self) -> bool {
        self.len() == 0
    }
    pub fn line_count(&self) -> usize {
        self.text.len_lines()
    }
    pub fn line_of(&self, at: usize) -> usize {
        self.text.byte_to_line(at)
    }
    pub fn line_start(&self, line: usize) -> usize {
        self.text.line_to_byte(line)
    }
    /// End of the line, before its line ending.
    pub fn line_end(&self, line: usize) -> usize {
        if line + 1 >= self.line_count() {
            return self.len();
        }
        let end = self.line_start(line + 1) - 1;
        if end > self.line_start(line) && self.text.byte(end - 1) == b'\r' { end - 1 } else { end }
    }
    pub fn slice(&self, range: Range<usize>) -> String {
        self.text.byte_slice(range).to_string()
    }
    /// The nearest character boundary at or before `at`.
    pub fn floor(&self, at: usize) -> usize {
        self.text.char_to_byte(self.text.byte_to_char(at.min(self.len())))
    }
    pub fn selections(&self) -> &[Selection] {
        &self.selections
    }
    /// Where the newest cursor is, which is usually the last.
    pub fn newest(&self) -> usize {
        self.added.unwrap_or(self.selections[self.selections.len() - 1].head)
    }
    pub fn is_modified(&self) -> bool {
        self.state != self.saved
    }

    /// Call when taking the snapshot to save, then pass the result to [`Self::mark_saved`]
    /// once it's written. The text may change in between.
    pub fn begin_save(&mut self) -> u64 {
        self.interrupted = if std::mem::take(&mut self.group_open) { (self.state, self.selections.clone()) } else { Default::default() };
        self.state
    }

    /// That save didn't happen after all. If you've done nothing since, your typing goes on.
    pub fn cancel_save(&mut self) {
        let (state, selections) = std::mem::take(&mut self.interrupted);
        self.group_open |= state == self.state && !selections.is_empty() && selections == self.selections;
    }

    /// Records that the text from that `begin_save` is what's on disk.
    pub fn mark_saved(&mut self, state: u64) {
        self.saved = state;
    }

    /// Changes since this was last called, for the language server.
    pub fn take_changes(&mut self) -> Vec<Change> {
        std::mem::take(&mut self.changes)
    }

    pub fn position(&self, at: usize) -> Position {
        let line = self.line_of(at);
        let units = |byte| self.text.char_to_utf16_cu(self.text.byte_to_char(byte));
        Position { line, utf16: units(at) - units(self.line_start(line)) }
    }

    /// Positions past the end of a line or of the text are moved back to it.
    pub fn offset(&self, position: Position) -> usize {
        let at = self.offset_in_ending(position);
        at.min(self.line_end(self.line_of(at)))
    }

    /// The same, but it can be inside a Windows line ending. Servers count the "\r" as a part of
    /// the line, so their changes can start or end after it. No cursor belongs there.
    pub fn offset_in_ending(&self, position: Position) -> usize {
        if position.line >= self.line_count() {
            return self.len();
        }
        let start = self.text.char_to_utf16_cu(self.text.line_to_char(position.line));
        let unit = start.saturating_add(position.utf16).min(self.text.len_utf16_cu());
        let end = if position.line + 1 < self.line_count() { self.line_start(position.line + 1) - 1 } else { self.len() };
        self.text.char_to_byte(self.text.utf16_cu_to_char(unit)).min(end)
    }

    // ---- Changing text ----

    /// The only way text changes. Edits use coordinates of the current text and must not
    /// overlap. Selections move with the text around them.
    pub fn edit(&mut self, edits: Vec<Edit>) {
        self.edit_as(edits, Kind::Other, None);
    }

    /// Says where the cursors belong after the edit that was just made, also when it's redone.
    pub fn place(&mut self, after: Vec<Selection>) {
        self.set_selections(after);
        if let Some(step) = self.undo.last_mut().and_then(|group| group.steps.last_mut()) {
            step.after = self.selections.clone();
        }
    }

    /// Like `edit`, but says where the cursors go, in coordinates of the new text.
    pub fn edit_to(&mut self, edits: Vec<Edit>, after: Vec<Selection>) {
        self.edit_as(edits, Kind::Other, Some(after));
    }

    /// Like `edit`, for characters that are still being composed. If they replace what was composed
    /// so far, it `continues` that, so that one undo takes away all of it.
    pub fn compose(&mut self, edits: Vec<Edit>, continues: bool) {
        self.composed = continues;
        self.edit_as(edits, Kind::Composing, None);
    }

    /// Makes the next edit the last one of what was being composed.
    pub fn finish_composing(&mut self) {
        self.composed = true;
    }

    /// Makes the next edit part of the typing that's going on, if so. The system does that to what
    /// was just typed, such as when you hold a key and choose an accent.
    pub fn correct_typing(&mut self) {
        self.composed = self.group_open;
    }

    fn edit_as(&mut self, mut edits: Vec<Edit>, kind: Kind, after: Option<Vec<Selection>>) {
        let composed = std::mem::take(&mut self.composed);
        edits.retain(|edit| !(edit.range.is_empty() && edit.text.is_empty()));
        if edits.is_empty() {
            if let Some(after) = after {
                self.selections = after;
                self.normalize();
            }
            return;
        }
        edits.sort_by_key(|edit| (edit.range.start, edit.range.end));
        assert!(edits.windows(2).all(|w| w[0].range.end <= w[1].range.start), "edits overlap");

        let before = self.selections.clone();
        let undo = self.apply(&edits);
        if let Some(after) = after {
            self.selections = after;
            self.normalize();
        }
        let step = Step { undo, before, after: self.selections.clone(), kind };
        let last = self.undo.last().and_then(|group| group.steps.last()).map(|step| step.kind);
        let joins = if composed { matches!(last, Some(Kind::Composing | Kind::Typing)) } else { self.group_open && last == Some(kind) };
        if joins {
            self.undo.last_mut().unwrap().steps.push(step);
        } else {
            self.undo.push(Group { steps: vec![step], leads_to: self.state });
        }
        self.newest_state += 1;
        self.state = self.newest_state;
        self.redo.clear();
        self.group_open = matches!(kind, Kind::Typing | Kind::Deleting);
        self.goals = vec![None; self.selections.len()];
    }

    /// Applies sorted edits and returns the edits that reverse them.
    fn apply(&mut self, edits: &[Edit]) -> Vec<Edit> {
        let mut undo = Vec::with_capacity(edits.len());
        let mut shift = 0isize;
        for edit in edits {
            let start = edit.range.start.strict_add_signed(shift);
            undo.push(Edit {
                range: start..start + edit.text.len(),
                text: self.slice_at(edit.range.clone(), shift),
            });
            shift += edit.text.len() as isize - edit.range.len() as isize;
            // Later edits haven't been applied yet, so apply this one now, already shifted.
            let end = start + edit.range.len();
            let new_end = start + edit.text.len();
            let mut change = Change {
                start: self.position(start),
                end: self.position(end),
                text: edit.text.clone(),
                bytes: ByteChange {
                    start,
                    old_end: end,
                    new_end,
                    start_point: self.point(start),
                    old_end_point: self.point(end),
                    new_end_point: (0, 0),
                },
            };
            let (from, to) = (self.text.byte_to_char(start), self.text.byte_to_char(end));
            self.text.remove(from..to);
            self.text.insert(from, &edit.text);
            change.bytes.new_end_point = self.point(new_end);
            self.changes.push(change);
        }
        // How far the edits before each one move the text.
        let mut total = 0isize;
        let shifts: Vec<isize> = edits
            .iter()
            .map(|edit| {
                let before = total;
                total += edit.text.len() as isize - edit.range.len() as isize;
                before
            })
            .collect();
        for selection in &mut self.selections {
            selection.anchor = moved(selection.anchor, edits, &shifts);
            selection.head = moved(selection.head, edits, &shifts);
        }
        for mark in &mut self.marks {
            *mark = moved(mark.start, edits, &shifts)..moved(mark.end, edits, &shifts);
        }
        self.normalize();
        self.version += 1;
        undo
    }

    fn point(&self, at: usize) -> (usize, usize) {
        let line = self.line_of(at);
        (line, at - self.line_start(line))
    }

    fn slice_at(&self, range: Range<usize>, shift: isize) -> String {
        self.slice(range.start.strict_add_signed(shift)..range.end.strict_add_signed(shift))
    }

    pub fn undo(&mut self) -> bool {
        let Some(group) = self.undo.pop() else { return false };
        let reversed = self.reverse(group);
        self.redo.push(reversed);
        true
    }

    pub fn redo(&mut self) -> bool {
        let Some(group) = self.redo.pop() else { return false };
        let reversed = self.reverse(group);
        self.undo.push(reversed);
        true
    }

    fn reverse(&mut self, group: Group) -> Group {
        let mut reversed = Vec::with_capacity(group.steps.len());
        for step in group.steps.into_iter().rev() {
            let undo = self.apply(&step.undo);
            self.selections = step.before.clone();
            self.normalize();
            // The cursors go back to where this change left them, wherever they've been since.
            reversed.push(Step { undo, before: step.after, after: step.before, kind: step.kind });
        }
        self.group_open = false;
        self.goals = vec![None; self.selections.len()];
        Group { steps: reversed, leads_to: std::mem::replace(&mut self.state, group.leads_to) }
    }

    /// Replaces every selection with `text`, as typing does.
    pub fn insert(&mut self, text: &str) {
        let kind = if text.contains('\n') || text.chars().nth(1).is_some() { Kind::Other } else { Kind::Typing };
        self.insert_each(|_, _| text.to_string(), kind);
    }

    /// Inserts spaces at every cursor, up to the next column that's a multiple of `width`. A tab is
    /// always that wide too, as it's drawn.
    pub fn insert_to_step(&mut self, width: usize) {
        let spaces = self.spaces_to_step(width);
        self.insert_each(|_, i| spaces[i].clone(), Kind::Other);
    }

    /// Those spaces, for every cursor or selection.
    pub fn spaces_to_step(&self, width: usize) -> Vec<String> {
        // Where the cursor before is, its last space, and the column of that once it's there. An
        // accent from after what it replaced sits on that space, and has no place of its own.
        let (mut line, mut at, mut last, mut column) = (usize::MAX, 0, "", 0);
        let mut spaces = vec![];
        for range in self.selections.iter().map(Selection::range) {
            if line != self.line_of(range.start) {
                line = self.line_of(range.start);
                (at, last, column) = (self.line_start(line), "", 0);
            }
            let before = last.to_string() + &self.slice(at..range.start);
            column += before.graphemes(true).map(|shown| if shown == "\t" { width } else { 1 }).sum::<usize>();
            let count = width - column % width;
            spaces.push(" ".repeat(count));
            (line, at, last, column) = (self.line_of(range.end), range.end, " ", column + count - 1);
        }
        spaces
    }

    /// Pastes. If there is one line per cursor, each cursor gets its own line. Lines end like
    /// the ones they're pasted into.
    pub fn paste(&mut self, text: &str) {
        let lines: Vec<&str> = text.lines().collect();
        if self.selections.len() > 1 && lines.len() == self.selections.len() {
            self.insert_each(|_, i| lines[i].to_string(), Kind::Other);
        } else {
            self.insert_each(|document, i| document.like(text, document.selections[i].range().start), Kind::Other);
        }
    }

    /// Pastes whole lines, which were copied or cut without selecting anything, above the ones the
    /// cursors are in. Those stay where they are in their lines.
    pub fn paste_lines(&mut self, text: &str) {
        if self.selections.iter().any(|selection| !selection.is_empty()) {
            return self.paste(text);
        }
        let mut into: Vec<usize> = self.selections.iter().map(|s| self.line_of(s.head)).collect();
        into.dedup();
        let lines: Vec<&str> = text.split_inclusive('\n').collect();
        let each = into.len() > 1 && lines.len() == into.len();
        let edits = into.iter().enumerate().map(|(i, line)| {
            let at = self.line_start(*line);
            Edit { range: at..at, text: self.like(if each { lines[i] } else { text }, at) }
        });
        self.edit(edits.collect());
    }

    /// The text with line endings like those around `at`.
    fn like(&self, text: &str, at: usize) -> String {
        // Nothing to go by.
        if self.line_count() == 1 {
            return text.to_string();
        }
        let unix = text.replace("\r\n", "\n");
        let ending = self.line_ending(self.line_of(at));
        if ending == "\n" { unix } else { unix.replace('\n', ending) }
    }

    /// Starts a new line with the current line's indentation.
    pub fn newline(&mut self) {
        self.newline_as(Indent::Keep, "");
    }

    /// How this line ends, or the one before if it's the last.
    pub fn line_ending(&self, line: usize) -> &'static str {
        let next = if line + 1 < self.line_count() { self.line_start(line + 1) } else { self.line_start(line) };
        if next >= 2 && self.text.byte(next - 2) == b'\r' { "\r\n" } else { "\n" }
    }

    fn insert_each(&mut self, text: impl Fn(&Self, usize) -> String, kind: Kind) {
        let edits: Vec<Edit> = (0..self.selections.len())
            .map(|i| Edit { range: self.selections[i].range(), text: text(self, i) })
            .collect();
        // Each cursor ends up after its own inserted text.
        let mut shift = 0isize;
        let after: Vec<Selection> = edits
            .iter()
            .map(|edit| {
                let at = edit.range.start.strict_add_signed(shift) + edit.text.len();
                shift += edit.text.len() as isize - edit.range.len() as isize;
                Selection::cursor(at)
            })
            .collect();
        self.edit_as(edits, kind, Some(after));
    }

    /// Deletes selections, or from each cursor to where `motion` leads.
    pub fn delete(&mut self, motion: Motion) {
        let places = self.destinations(motion, &mut vec![None; self.selections.len()]);
        let mut ranges: Vec<Range<usize>> = self
            .selections
            .iter()
            .zip(places)
            .map(|(selection, mut to)| {
                if !selection.is_empty() {
                    return selection.range();
                }
                let at = selection.head;
                // That moves right in the indentation, but this deletes only what's on the left.
                if matches!(motion, Motion::LineStart) && to > at {
                    to = self.line_start(self.line_of(at));
                }
                // Find can leave the cursor between a letter and its accent. They go together.
                let start = self.grapheme_start(at);
                if to >= at { start..to } else { to..if start < at { self.next_grapheme(at) } else { at } }
            })
            .collect();
        // Word deletions from nearby cursors can overlap.
        ranges.sort_by_key(|range| range.start);
        let mut merged: Vec<Range<usize>> = vec![];
        for range in ranges {
            match merged.last_mut() {
                Some(last) if range.start < last.end => last.end = last.end.max(range.end),
                _ => merged.push(range),
            }
        }
        let edits = merged.into_iter().map(|range| Edit { range, text: String::new() }).collect();
        self.edit_as(edits, Kind::Deleting, None);
    }

    /// Deletes what's selected, and nothing at cursors without a selection.
    pub fn delete_selected(&mut self) {
        let selected = self.selections.iter().filter(|selection| !selection.is_empty());
        let edits = selected.map(|selection| Edit { range: selection.range(), text: String::new() }).collect();
        self.edit_as(edits, Kind::Deleting, None);
    }

    /// Deletes what [`Self::copy`] copies. Undo gives the cursors back as they were.
    pub fn cut(&mut self) {
        if self.selections.iter().any(|selection| !selection.is_empty()) {
            // Exactly what was copied, so nothing at the other cursors.
            let selected = self.selections.iter().filter(|selection| !selection.is_empty());
            return self.edit(selected.map(|selection| Edit { range: selection.range(), text: String::new() }).collect());
        }
        let mut lines: Vec<usize> = self.selections.iter().map(|s| self.line_of(s.head)).collect();
        lines.dedup();
        let end = |line| if line + 1 < self.line_count() { self.line_start(line + 1) } else { self.len() };
        let edits = lines.into_iter().map(|line| Edit { range: self.line_start(line)..end(line), text: String::new() });
        self.edit(edits.collect());
    }

    /// Swaps the lines with cursors or selections with the line above or below them.
    pub fn move_lines(&mut self, down: bool) {
        let mut blocks: Vec<(usize, usize)> = vec![];
        for selection in &self.selections {
            let range = selection.range();
            let (first, mut last) = (self.line_of(range.start), self.line_of(range.end));
            // A selection that ends at the very start of a line doesn't include that line.
            if last > first && self.line_start(last) == range.end {
                last -= 1;
            }
            match blocks.last_mut() {
                Some(block) if first <= block.1 + 1 => block.1 = block.1.max(last),
                _ => blocks.push((first, last)),
            }
        }
        let stuck = if down { blocks[blocks.len() - 1].1 + 1 >= self.line_count() } else { blocks[0].0 == 0 };
        if stuck {
            return;
        }
        let mut moved = self.selections.clone();
        let mut edits = vec![];
        for (first, last) in blocks {
            let (top, bottom) = if down { (first, last + 1) } else { (first - 1, last) };
            // The two parts trade places around the line ending between them.
            let middle = if down { last } else { top };
            let (start, end) = (self.line_start(top), self.line_end(bottom));
            let (split, next) = (self.line_end(middle), self.line_start(middle + 1));
            let (upper, between, lower) = (self.slice(start..split), self.slice(split..next), self.slice(next..end));
            // The block moves by the length of the line it passes, and one line ending.
            let step = if down { (lower.len() + between.len()) as isize } else { -((upper.len() + between.len()) as isize) };
            let (from, to) = (self.line_start(first), self.line_end(last));
            for (new, old) in moved.iter_mut().zip(&self.selections) {
                if (from..=to).contains(&old.range().start) {
                    // The end can be at the start of the next line, which doesn't move along.
                    let shift = |at: usize| at.min(to).strict_add_signed(step);
                    *new = Selection { anchor: shift(old.anchor), head: shift(old.head) };
                }
            }
            edits.push(Edit { range: start..end, text: lower + &between + &upper });
        }
        self.edit_to(edits, moved);
    }

    // ---- Selections ----

    pub fn set_selections(&mut self, selections: Vec<Selection>) {
        assert!(!selections.is_empty());
        self.selections = selections
            .into_iter()
            .map(|s| Selection { anchor: self.floor(s.anchor), head: self.floor(s.head) })
            .collect();
        self.goals = vec![None; self.selections.len()];
        self.normalize();
        self.group_open = false;
    }

    pub fn move_all(&mut self, motion: Motion, extend: bool) {
        self.group_open = false;
        let mut goals = self.goals.clone();
        goals.resize(self.selections.len(), None);
        let places = self.destinations(motion, &mut goals);
        let moved = self.selections.iter().zip(places).map(|(selection, to)| {
            // Left and right first collapse a selection to that side.
            let head = match motion {
                Motion::Left if !extend && !selection.is_empty() => selection.range().start,
                Motion::Right if !extend && !selection.is_empty() => selection.range().end,
                _ => to,
            };
            Selection { anchor: if extend { selection.anchor } else { head }, head }
        });
        let moved = moved.collect();
        self.selections = moved;
        self.goals = goals;
        self.normalize();
    }

    /// Where each cursor gets to. Those in the same word or line look at it together, because it can
    /// be a very long one with many cursors.
    fn destinations(&self, motion: Motion, goals: &mut [Option<usize>]) -> Vec<usize> {
        let heads: Vec<usize> = self.selections.iter().map(|selection| selection.head).collect();
        let rows = match motion {
            Motion::Up => Some(-1),
            Motion::Down => Some(1),
            Motion::Rows(rows) => Some(rows),
            _ => None,
        };
        if let Some(rows) = rows {
            return self.vertical(&heads, rows, goals);
        }
        goals.fill(None);
        // From everywhere in here, it's the same word.
        let mut word = 0..0;
        // The line that was last looked at, and where its indentation ends.
        let mut indent = (usize::MAX, 0);
        let to = |at: usize| match motion {
            Motion::Left => self.previous_grapheme(at),
            Motion::Right => self.next_grapheme(at),
            Motion::WordLeft => {
                if at <= word.start || at > word.end {
                    word = self.word_left(at)..at;
                }
                word.start
            }
            Motion::WordRight => {
                if at < word.start || at >= word.end {
                    word = at..self.word_right(at);
                }
                word.end
            }
            Motion::LineStart => {
                // First to the indentation, then to the very start.
                let line = self.line_of(at);
                let start = self.line_start(line);
                if indent.0 != line {
                    let blank = self.text.byte_slice(start..).bytes().take_while(|byte| matches!(byte, b' ' | b'\t'));
                    indent = (line, start + blank.count());
                }
                if indent.1 != at { indent.1 } else { start }
            }
            Motion::LineEnd => self.line_end(self.line_of(at)),
            Motion::DocumentStart => 0,
            _ => self.len(),
        };
        // To the left, the last cursor in a word sees all of it.
        if motion == Motion::WordLeft {
            let mut places: Vec<usize> = heads.into_iter().rev().map(to).collect();
            places.reverse();
            return places;
        }
        heads.into_iter().map(to).collect()
    }

    /// Where cursors get to when they move by `rows`. They have to be in order. Those in the same
    /// line go through it together, because it can be a very long one.
    fn vertical(&self, heads: &[usize], rows: isize, goals: &mut [Option<usize>]) -> Vec<usize> {
        let lines: Vec<usize> = heads.iter().map(|at| self.line_of(*at)).collect();
        let (mut line, mut i, mut column) = (usize::MAX, 0, 0);
        for n in 0..heads.len() {
            if line != lines[n] {
                (line, i, column) = (lines[n], self.line_start(lines[n]), 0);
            }
            if goals[n].is_none() {
                while i < heads[n] {
                    i = self.next_grapheme(i);
                    column += 1;
                }
                goals[n] = Some(column);
            }
        }
        let last = self.line_count() - 1;
        let mut order: Vec<usize> = (0..heads.len()).collect();
        order.sort_by_key(|n| (lines[*n].saturating_add_signed(rows).min(last), goals[*n]));
        let mut found = vec![0; heads.len()];
        let mut line = usize::MAX;
        for n in order {
            let target = lines[n].saturating_add_signed(rows).min(last);
            if target == lines[n] {
                found[n] = if rows < 0 { 0 } else { self.len() };
                continue;
            }
            if line != target {
                (line, i, column) = (target, self.line_start(target), 0);
            }
            let end = self.line_end(target);
            while i < end && Some(column) < goals[n] {
                i = self.next_grapheme(i);
                column += 1;
            }
            found[n] = i.min(end);
        }
        found
    }

    fn next_grapheme(&self, at: usize) -> usize {
        self.grapheme(at, true)
    }
    fn previous_grapheme(&self, at: usize) -> usize {
        self.grapheme(at, false)
    }

    /// Steps over one visible character, such as "é" or a flag, however many code points it has.
    fn grapheme(&self, at: usize, forward: bool) -> usize {
        let mut cursor = GraphemeCursor::new(at, self.len(), true);
        let (mut chunk, mut start, ..) = self.text.chunk_at_byte(at);
        // Backwards from the start of a chunk, look at the one before.
        if !forward && at == start && at > 0 {
            (chunk, start, ..) = self.text.chunk_at_byte(at - 1);
        }
        loop {
            let result = if forward {
                cursor.next_boundary(chunk, start)
            } else {
                cursor.prev_boundary(chunk, start)
            };
            match result {
                Ok(Some(boundary)) => return boundary,
                Ok(None) => return if forward { self.len() } else { 0 },
                Err(GraphemeIncomplete::NextChunk) => {
                    (chunk, start, ..) = self.text.chunk_at_byte(start + chunk.len());
                }
                Err(GraphemeIncomplete::PrevChunk) => {
                    (chunk, start, ..) = self.text.chunk_at_byte(start - 1);
                }
                Err(GraphemeIncomplete::PreContext(end)) => {
                    let (context, context_start, ..) = self.text.chunk_at_byte(end - 1);
                    cursor.provide_context(&context[..end - context_start], context_start);
                }
                Err(GraphemeIncomplete::InvalidOffset) => unreachable!("cursor left its chunk"),
            }
        }
    }

    fn class(c: char) -> u8 {
        if c.is_whitespace() {
            0
        } else if c.is_alphanumeric() || c == '_' {
            1
        } else {
            2
        }
    }

    /// Where the visible character that `at` is in starts.
    fn grapheme_start(&self, at: usize) -> usize {
        if at < self.len() { self.previous_grapheme(self.next_grapheme(at)) } else { at }
    }

    /// How far characters of this class go on from `at`. Accents and the like, which can be code
    /// points of their own, belong to the letter before them.
    fn class_end(&self, mut at: usize, class: u8) -> usize {
        for c in self.text.chars_at(self.text.byte_to_char(at)) {
            if Self::class(c) != class && (c.is_ascii() || self.grapheme_start(at) == at) {
                break;
            }
            at += c.len_utf8();
        }
        at
    }

    /// The same to the left.
    fn class_start(&self, at: usize, class: u8) -> usize {
        let (mut start, mut before) = (at, at);
        for c in self.text.chars_at(self.text.byte_to_char(at)).reversed() {
            before -= c.len_utf8();
            if !c.is_ascii() && self.grapheme_start(before) != before {
                continue;
            }
            if Self::class(c) != class {
                break;
            }
            start = before;
        }
        start
    }

    fn word_right(&self, at: usize) -> usize {
        let start = self.class_end(self.grapheme_start(at), 0);
        let next = self.text.get_char(self.text.byte_to_char(start));
        next.map_or(start, |c| self.class_end(start, Self::class(c)))
    }

    fn word_left(&self, at: usize) -> usize {
        let end = self.class_start(at, 0);
        let next = self.text.get_char(self.text.byte_to_char(self.previous_grapheme(end)));
        next.map_or(end, |c| self.class_start(end, Self::class(c)))
    }

    /// The word touching `at`, or an empty range.
    pub fn word_at(&self, at: usize) -> Range<usize> {
        let at = self.grapheme_start(at);
        self.class_start(at, 1)..self.class_end(at, 1)
    }

    pub fn select_all(&mut self) {
        self.set_selections(vec![Selection { anchor: 0, head: self.len() }]);
    }

    pub fn single_cursor(&mut self) {
        let first = self.selections[0];
        let keep = if self.selections.len() > 1 { first } else { Selection::cursor(first.head) };
        self.set_selections(vec![keep]);
    }

    /// Adds a cursor on the line above the first one, or below the last one.
    pub fn add_cursor(&mut self, down: bool) {
        let index = if down { self.selections.len() - 1 } else { 0 };
        let from = self.selections[index];
        let line = self.line_of(from.head);
        if (down && line + 1 >= self.line_count()) || (!down && line == 0) {
            return;
        }
        // In the column that the first of them had, also after a shorter line.
        let mut goal = [self.goals[index]];
        let at = self.vertical(&[from.head], if down { 1 } else { -1 }, &mut goal)[0];
        self.goals[index] = goal[0];
        self.goals.push(goal[0]);
        self.selections.push(Selection::cursor(at));
        self.normalize();
        self.added = Some(at);
        self.group_open = false;
    }

    /// Sublime's ⌘D: select the word, then add its next occurrence each time. From a cursor, only
    /// whole words follow, so `i` isn't found in `if`. What you selected yourself is found anywhere.
    pub fn select_next(&mut self) {
        if self.selections.iter().any(Selection::is_empty) {
            let cursors = self.selections.iter().all(Selection::is_empty);
            // Many cursors can be in the same long one.
            let mut word = 0..0;
            let words = self.selections.iter().map(|selection| {
                if !selection.is_empty() {
                    return *selection;
                }
                if word.is_empty() || !(word.start..=word.end).contains(&selection.head) {
                    word = self.word_at(selection.head);
                }
                Selection { anchor: word.start, head: word.end }
            });
            self.set_selections(words.collect());
            self.words = cursors;
            return;
        }
        let last = self.selections[self.selections.len() - 1].range();
        let needle = self.slice(last.clone());
        // Search a copy: simple, and only runs when the key is pressed.
        let text = self.text.to_string();
        // Between the selections, so it can't overlap one.
        let ends = std::iter::once(0).chain(self.selections.iter().map(|s| s.range().end));
        let before = ends.zip(self.selections.iter().map(|s| s.range().start)).map(|(end, start)| end..start);
        let gaps = std::iter::once(last.end..text.len()).chain(before);
        let words = self.words;
        let fits = |start: usize| !words || self.word_at(start) == (start..start + needle.len());
        let found = gaps.into_iter().find_map(|gap| {
            let from = gap.start;
            text[gap].match_indices(&needle).map(|(at, _)| from + at).find(|start| fits(*start))
        });
        if let Some(start) = found {
            let mut selections = self.selections.clone();
            selections.push(Selection { anchor: start, head: start + needle.len() });
            self.set_selections(selections);
            self.added = Some(start + needle.len());
            self.words = words;
        }
    }

    /// Text to copy: each selection, or the whole line for a bare cursor.
    pub fn copy(&self) -> String {
        if self.selections.iter().all(Selection::is_empty) {
            let mut lines: Vec<usize> = self.selections.iter().map(|s| self.line_of(s.head)).collect();
            lines.dedup();
            return lines
                .into_iter()
                .map(|line| self.slice(self.line_start(line)..self.line_end(line)) + "\n")
                .collect();
        }
        let parts: Vec<String> =
            self.selections.iter().filter(|s| !s.is_empty()).map(|s| self.slice(s.range())).collect();
        parts.join("\n")
    }

    /// Sorts selections and merges any that overlap or coincide.
    fn normalize(&mut self) {
        self.added = None;
        self.words = false;
        let mut goals = std::mem::take(&mut self.goals);
        goals.resize(self.selections.len(), None);
        let mut all: Vec<_> = std::mem::take(&mut self.selections).into_iter().zip(goals).collect();
        all.sort_by_key(|(selection, _)| (selection.range().start, selection.range().end));
        for (next, goal) in all {
            if let Some(last) = self.selections.last_mut() {
                let (a, b) = (last.range(), next.range());
                let touching = b.start < a.end || (b.start == a.end && (a.is_empty() || b.is_empty()));
                if touching {
                    let (start, end) = (a.start, a.end.max(b.end));
                    let reversed = if a.is_empty() { next.head < next.anchor } else { last.head < last.anchor };
                    *last = if reversed {
                        Selection { anchor: end, head: start }
                    } else {
                        Selection { anchor: start, head: end }
                    };
                    continue;
                }
            }
            self.selections.push(next);
            self.goals.push(goal);
        }
    }
}

/// Where an offset ends up after sorted edits. Text inserted exactly at it goes before it.
fn moved(at: usize, edits: &[Edit], shifts: &[isize]) -> usize {
    let before = edits.partition_point(|edit| edit.range.start <= at);
    let Some(last) = before.checked_sub(1) else { return at };
    let (edit, shift) = (&edits[last], shifts[last]);
    if edit.range.end > at {
        // It was inside replaced text.
        return edit.range.start.strict_add_signed(shift) + edit.text.len();
    }
    at.strict_add_signed(shift + edit.text.len() as isize - edit.range.len() as isize)
}

#[cfg(test)]
mod tests;
