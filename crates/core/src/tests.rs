use super::*;

struct Rng(u64);
impl Rng {
    fn below(&mut self, n: usize) -> usize {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        (self.0 % n as u64) as usize
    }
}

fn text(document: &Document) -> String {
    document.slice(0..document.len())
}

/// `|` marks a cursor and `[` `]` a selection.
fn doc(marked: &str) -> Document {
    let (mut plain, mut selections, mut open) = (String::new(), vec![], None);
    for c in marked.chars() {
        match c {
            '|' => selections.push(Selection::cursor(plain.len())),
            '[' => open = Some(plain.len()),
            ']' => selections.push(Selection { anchor: open.take().unwrap(), head: plain.len() }),
            c => plain.push(c),
        }
    }
    let mut document = Document::new(&plain);
    document.set_selections(selections);
    document
}

fn show(document: &Document) -> String {
    let mut out = text(document);
    for s in document.selections().iter().rev() {
        if s.is_empty() {
            out.insert(s.head, '|');
        } else {
            out.insert(s.range().end, ']');
            out.insert(s.range().start, '[');
        }
    }
    out
}

fn check(document: &Document) {
    let selections = document.selections();
    assert!(!selections.is_empty());
    let text = text(document);
    for s in selections {
        assert!(text.is_char_boundary(s.anchor) && text.is_char_boundary(s.head));
    }
    for pair in selections.windows(2) {
        assert!(pair[0].range().end <= pair[1].range().start, "{selections:?}");
        assert_ne!(pair[0], pair[1]);
    }
}

/// Replays changes the way a language server would, using UTF-16 positions.
fn replay(server: &mut String, changes: Vec<Change>) {
    for change in changes {
        let offset = |p: Position| {
            let start: usize = server.split_inclusive('\n').take(p.line).map(str::len).sum();
            let (mut units, mut at) = (0, start);
            for c in server[start..].chars() {
                if units >= p.utf16 {
                    break;
                }
                units += c.len_utf16();
                at += c.len_utf8();
            }
            at
        };
        let range = offset(change.start)..offset(change.end);
        server.replace_range(range, &change.text);
    }
}

#[test]
fn random_editing_undoes_and_redoes_exactly() {
    let pieces = ["a", " ", "\n", "é", "漢", "🙂", "🇬🇧", "\r\n", "word word", "e\u{301}", "(x)"];
    let motions = [
        Motion::Left, Motion::Right, Motion::Up, Motion::Down, Motion::WordLeft, Motion::WordRight,
        Motion::LineStart, Motion::LineEnd, Motion::DocumentStart, Motion::DocumentEnd, Motion::Rows(3),
    ];
    for seed in 1..=150u64 {
        let mut rng = Rng(seed.wrapping_mul(0x9E37_79B9_7F4A_7C15));
        // Longer than one rope chunk, so characters cross chunk edges.
        let original = "fn main() {\n\tlet 漢字 = \"🙂🇬🇧\";\r\n}\n\n".repeat(1 + rng.below(80));
        let mut document = Document::new(&original);
        let mut server = original.clone();
        for _ in 0..200 {
            match rng.below(17) {
                16 => document.insert_to_step(4),
                15 => {
                    // Characters that are composed in parts, and finished or left as they are.
                    let steps = document.undo.len();
                    for part in 0..3 {
                        let edits = document.selections().iter().map(|s| Edit { range: s.range(), text: ["´", "ni", "漢"][part].into() }).collect();
                        document.compose(edits, part > 0);
                        let selected = document.selections().iter().map(|s| Selection { anchor: s.head - ["´", "ni", "漢"][part].len(), head: s.head }).collect();
                        document.set_selections(selected);
                    }
                    if rng.below(2) == 0 {
                        document.finish_composing();
                        document.insert("é");
                    }
                    assert_eq!(document.undo.len(), steps + 1);
                }
                13 => document.backspace("    "),
                14 => { document.type_aligned([")", "}", ":"][rng.below(3)], [Indent::Python, Indent::Braces][rng.below(2)]); }
                12 => document.move_lines(rng.below(2) == 0),
                0..=3 => document.insert(pieces[rng.below(pieces.len())]),
                4 => document.newline_as([Indent::Keep, Indent::Python, Indent::Braces][rng.below(3)], "    "),
                5 => document.delete(motions[rng.below(6)]),
                6 => document.add_cursor(rng.below(2) == 0),
                7 => document.select_next(),
                8 => { document.undo(); }
                9 => { document.redo(); }
                10 => {
                    let at = rng.below(document.len() + 1);
                    let to = rng.below(document.len() + 1);
                    document.set_selections(vec![Selection { anchor: at, head: at }, Selection { anchor: to, head: (to + 9).min(document.len()) }]);
                }
                _ => document.move_all(motions[rng.below(motions.len())], rng.below(2) == 0),
            }
            check(&document);
            replay(&mut server, document.take_changes());
            assert_eq!(server, text(&document), "language server went out of step");
        }
        let last = text(&document);
        // Anything already undone during the run comes back too, so count what was done.
        let done = document.undo.len();
        while document.undo() { check(&document); }
        assert_eq!(text(&document), original);
        assert!(!document.is_modified());
        for _ in 0..done { assert!(document.redo()); check(&document); }
        assert_eq!(text(&document), last);
        while document.redo() { check(&document); }
        replay(&mut server, document.take_changes());
        assert_eq!(server, text(&document));
    }
}

#[test]
fn deletes_only_what_it_should() {
    for (before, after) in [("|    foo", "|    foo"), ("  |  foo", "|  foo"), ("    |foo", "|foo"), ("    fo|o", "    |o")] {
        let mut document = doc(before);
        document.delete(Motion::LineStart);
        assert_eq!(show(&document), after, "{before}");
    }
    let mut document = Document::new("foo\nbar\n");
    document.set_selections(vec![Selection { anchor: 0, head: 2 }, Selection::cursor(6)]);
    assert_eq!(document.copy(), "fo");
    document.delete_selected();
    assert_eq!(text(&document), "o\nbar\n");
}

#[test]
fn pasted_lines_end_like_the_others() {
    let pasted = |into: &str, at: usize, pasted: &str| {
        let mut document = Document::new(into);
        document.set_selections(vec![Selection::cursor(at)]);
        document.paste(pasted);
        text(&document)
    };
    assert_eq!(pasted("a\r\nb\r\n", 3, "x\ny\n"), "a\r\nx\r\ny\r\nb\r\n");
    assert_eq!(pasted("a\nb\n", 2, "x\r\ny\r\n"), "a\nx\ny\nb\n");
    assert_eq!(pasted("", 0, "x\r\ny"), "x\r\ny", "as it is, if there's nothing to go by");
    // At every cursor like the lines around that one.
    let mut document = Document::new("a\nb\r\n");
    document.set_selections(vec![Selection::cursor(1), Selection::cursor(3)]);
    document.paste("x\r\ny\nz");
    assert_eq!(text(&document), "ax\ny\nz\nbx\r\ny\r\nz\r\n");
}

#[test]
fn indentation_with_odd_text() {
    let enter = |before: &str, language| {
        let mut document = Document::new(before);
        document.set_selections(vec![Selection::cursor(before.len())]);
        document.newline_as(language, "    ");
        text(&document)[before.len() + 1..].to_string()
    };
    // Letters of any size before an apostrophe.
    for line in ["café'", "élan's", "#error café's {", "漢'"] { enter(line, Indent::Braces); }
    // Quick, however many separators a number has.
    let started = std::time::Instant::now();
    assert_eq!(enter(&format!("  int n = 1{};", "'0".repeat(200_000)), Indent::Braces), "  ");
    assert!(started.elapsed().as_secs() < 5);
    assert_eq!(enter("f(0xFF'FF, L'(', u8'{', x_1);", Indent::Braces), "");
    // The end of brackets that go over several lines belongs to where they began.
    assert_eq!(enter("  def f(\n        a,\n        b):", Indent::Python), "      ");
    assert_eq!(enter("x = f(a,\n      g(b,\n        c))", Indent::Python), "");
    assert_eq!(enter("  void f(int a,\n         int b) {", Indent::Braces), "      ");
    for language in [Indent::Python, Indent::Braces] {
        assert_eq!(enter("f(g(1,\n    2),", language), "    ", "f( is still open");
        assert_eq!(enter("  f(g(1,\n      2),\n    3)", language), "  ");
    }
}

#[test]
fn knows_what_is_in_a_string_or_comment() {
    let inside = |text: &str, language| Document::new(text).is_in_text(text.len(), language) == Some(true);
    for text in ["print(\"use ", "x = 'a", "\"\"\"a\nb ", "'a\\'", "# don't ", "x = 1 # é", "s = \"first\\\nsecond ", "s = 'a\\\r\nb\\\r\nc"] { assert!(inside(text, Indent::Python), "{text}"); }
    for text in ["print(\"use\"", "x = ", "'#' ", "# a\nx = ", "s = 'a\\\nb' ", "x = 1 + \\\n ", "\"\"\"a\nb\"\"\" "] { assert!(!inside(text, Indent::Python), "{text}"); }
    for text in ["f\"{a[\"key", "f\"\"\"{val}", "f\"\"\"a {{", "f\"\"\"{x:", "f\"\"\"{x\ny} z", "f\"\"\"a {\nb c\nd\"\"\" + \"e", "f\"{a[\"key\"]} b ", "f'{{ ", "f'{x:#", "rf'\\{x} ", "f'{x:>{n}} ", "f\"{(\n    42 # don't ", "f\"{(\n    42\n)}run ", "f\"{\n    x:.2f} run ", "f\"{\n    x:{\n  w}.2f} run ", "f\"{x:", "f'{(\n    a\n  ):>10", "f'{f\"{\n    a\n}b", "f\"{'''one\ntwo ", "f\"{'''one\ntwo'''} three ", "f\"{\n  x[\"a", "f'{x} \\\n{y} "] { assert!(inside(text, Indent::Python), "{text}"); }
    for text in ["f\"{a[\"key\"]}\" ", "f\"\"\"a {val", "f'''a\n{x['k']} {val", "f\"\"\"\n{\n  val", "f\"\"\"{x:.2f} b\"\"\" ", "f'{f\"{x", "print(f\"{val", "f\"{x} {", "f\"{1 +\n    val", "f'{{' ", "f'{x:#x}' ", "f'{x:>{n}}' ", "f'{ {1: 2}[1] }' ", "f'{f\"{x}\"}' ", "f\"{(\n    42\n)}\"", "f'{\n  f\"{[\n  1]}\"\n}' ", "f'{x\ny ", "f\"{(\n    42", "f\"{1 +\n    2}\"", "f\"{\n    x:.2f} run\"", "f\"{x:>{w}} {y:\" ", "s = f\"{'''one\ntwo'''}\"", "s = f\"{'one\\\ntwo'}\"", "f\"{(\n    42  # don't (\n)}\"", "'{' ", "if'{'x ", "f'{x} \\\n{y}' "] { assert!(!inside(text, Indent::Python), "{text}"); }
    for text in ["// run: \\\n  echo ", "// a \\\r\nb \\\r\nc", "// a \\ \t\n b", "s = \"a\\ \n b", "s = \"a\\\\\nn b", "s = \"a\\\\ \r\n\" b", "c = '\\\\\n\\\n'"] { assert!(inside(text, Indent::Braces), "{text}"); }
    for text in ["// a\nb", "s = \"\\\n\\\n\" b", "s = \"a\\\\\nn\" + ", "s = \"a\\\n\" + ", "// a \\\nb\nc", "# a \\\nb"] { assert!(!inside(text, Indent::Braces), "{text}"); }
    assert!(!inside("# a \\\nb", Indent::Python));
    // Something far above could be a string that's still open.
    let long = "x = 1\n".repeat(60_000);
    assert_eq!(Document::new(&long).is_in_text(100_000, Indent::Python), Some(false));
    assert_eq!(Document::new(&format!("{}{long}", "\"\"\"\n")).is_in_text(100_000, Indent::Python), Some(true));
    assert_eq!([100, long.len()].map(|at| Document::new(&long).is_in_text(at, Indent::Python)), [Some(false), None]);
    assert_eq!(Document::new("'a").is_in_text(2, Indent::Keep), None);
    assert!(inside("// é", Indent::Braces) && inside("/* a\n b", Indent::Braces) && !inside("/* a */ ", Indent::Braces) && !inside("a / b", Indent::Braces));
    assert!(inside("auto s = R\"(a\n", Indent::Braces) && !inside("int n = 1'0", Indent::Braces) && !inside("\"a", Indent::Keep));
}

#[test]
fn indentation_far_down_a_file() {
    let string = format!("s = \"\"\"\n{}  (\n        |\n\"\"\"", "x\n".repeat(6000));
    assert!(typing(&string, ")", Indent::Python).ends_with("\n        )|\n\"\"\""));
    // Too far down to know what's in a string, so nothing is taken away. In plain text it's never one.
    let far = format!("{}s = \"\"\"\n        |\n\"\"\"", "x = 'some text'\n".repeat(40_000));
    for (language, kept) in [(Indent::Python, "        "), (Indent::Braces, "        "), (Indent::Keep, "")] {
        assert!(typing(&far, "⏎", language).ends_with(&format!("\n{kept}\n        |\n\"\"\"")), "{language:?}");
    }
    // Whatever is a few thousand lines above.
    let block = "def f():\n    \"\"\"One.\n\n    Two.\n    \"\"\"\n    return 1\n\n";
    for lines in 0..7 {
        let text = format!("{}{}def g():|", block.repeat(900), "\n".repeat(lines));
        assert!(typing(&text, "⏎", Indent::Python).ends_with("def g():\n    |"), "{lines}");
    }
}

#[test]
fn enter_with_very_long_lines() {
    // Going through the line again for each of these would take minutes.
    let started = std::time::Instant::now();
    let count = 100_000;
    let mut document = Document::new(&"{\"n\": 1},".repeat(count));
    document.set_selections((1..=count).map(|i| Selection::cursor(i * 9)).collect());
    document.newline_as(Indent::Braces, "    ");
    assert!(text(&document) == "{\"n\": 1},\n".repeat(count));
    document.undo();
    document.newline_as(Indent::Keep, "    ");
    assert!(text(&document) == "{\"n\": 1},\n".repeat(count));
    assert!(started.elapsed().as_secs() < 30, "{:?}", started.elapsed());
    // Nor may the spaces after or before each of them be read again.
    for (before, language, cursors) in [("x", Indent::Keep, false), ("x", Indent::Keep, true), ("{", Indent::Braces, true), ("", Indent::Keep, false), ("", Indent::Python, true)] {
        let mut document = Document::new(&format!("{before}{}", " ".repeat(count)));
        let from = |i: usize| before.len() + i;
        document.set_selections((0..count).map(|i| Selection { anchor: from(if cursors { i + 1 } else { i }), head: from(i + 1) }).collect());
        let started = std::time::Instant::now();
        document.newline_as(language, "    ");
        assert!(started.elapsed().as_secs() < 10, "{:?}", started.elapsed());
        assert_eq!(document.selections().len(), count);
        document.undo();
        let started = std::time::Instant::now();
        document.backspace("    ");
        assert!(started.elapsed().as_secs() < 10, "{:?}", started.elapsed());
    }
    // One in the same spaces sees what's after them, and one in others doesn't.
    assert_eq!(typing("{ | | }  {|  x | ", "⏎", Indent::Braces), "{ \n    |\n \n    |\n }  {\n    |  x \n| ");
    // What's after the cursor doesn't matter, however long it is.
    let long = "0,".repeat(300_000);
    assert!(typing(&format!("values = (|{long})"), "⏎", Indent::Python).starts_with("values = (\n    |0,"));
    assert!(typing(&format!("vector<int> v = {{|{long}}};"), "⏎", Indent::Braces).starts_with("vector<int> v = {\n    |0,"));
    assert!(typing(&format!("f(\n    |{long}"), ")", Indent::Python).starts_with("f(\n)|0,"));
    assert_eq!(Document::new(&format!("# a{long}")).is_in_text(3, Indent::Python), Some(true));
    // Shorter ones are still read, and what's kept is the same as anywhere.
    assert_eq!(typing("  f(1,| g {|}", "⏎", Indent::Braces), "  f(1,\n  | g {\n      |\n  }");
    assert_eq!(typing("\t \u{a0}|x|", "⏎", Indent::Keep), "\t \u{a0}\n\t |x\n\t |");
}

#[test]
fn redo_restores_the_text() {
    let mut document = doc("one| two");
    document.insert("!");
    document.newline();
    document.insert("x");
    let end = show(&document);
    while document.undo() {}
    assert_eq!(show(&document), "one| two");
    while document.redo() {}
    assert_eq!(show(&document), end);
}

#[test]
fn redo_goes_back_to_the_change() {
    let mut document = doc("a|\nb\n\tif c");
    let places = [1, 4, 11];
    document.insert("1");
    document.set_selections(vec![Selection::cursor(places[1])]);
    document.insert("2");
    document.set_selections(vec![Selection::cursor(places[2])]);
    document.newline();
    document.set_selections(vec![Selection::cursor(0)]);
    for _ in 0..3 { document.undo(); }
    assert_eq!(show(&document), "a|\nb\n\tif c");
    for after in ["a1|\nb\n\tif c", "a1\nb2|\n\tif c", "a1\nb2\n\tif c\n\t|"] {
        assert!(document.redo());
        assert_eq!(show(&document), after);
    }
    for before in ["a1\nb2\n\tif c|", "a1\nb|\n\tif c", "a|\nb\n\tif c"] {
        assert!(document.undo());
        assert_eq!(show(&document), before);
    }
    // Moving a line says itself where the cursor goes.
    let mut document = doc("o|ne\ntwo");
    document.move_lines(true);
    document.set_selections(vec![Selection::cursor(0)]);
    document.undo();
    document.redo();
    assert_eq!(show(&document), "two\no|ne");
}

#[test]
fn typing_is_one_undo_step_until_the_cursor_moves() {
    let mut document = doc("|");
    for c in ["a", "b", "c"] { document.insert(c); }
    document.move_all(Motion::Left, false);
    document.insert("X");
    assert_eq!(show(&document), "abX|c");
    document.undo();
    assert_eq!(show(&document), "ab|c");
    document.undo();
    assert_eq!(show(&document), "|");
}

#[test]
fn several_cursors() {
    let mut document = doc("|foo bar foo\nfoo");
    document.select_next();
    assert_eq!(show(&document), "[foo] bar foo\nfoo");
    document.select_next();
    document.select_next();
    document.insert("x");
    assert_eq!(show(&document), "x| bar x|\nx|");
    document.delete(Motion::Left);
    assert_eq!(show(&document), "| bar |\n|");
    document.undo();
    document.undo();
    assert_eq!(show(&document), "[foo] bar [foo]\n[foo]");
    document.paste("1\n2\n3");
    assert_eq!(show(&document), "1| bar 2|\n3|");
}

#[test]
fn selecting_the_next_one_leaves_the_others_as_they_are() {
    for (before, after) in [("a[aa]aa", "a[aa][aa]"), ("--[---]-----", "--[---][---]--"), (" [    ]   ", " [    ]   "), ("ab[aba]b aba", "ab[aba]b [aba]"), ("a[aa]aa [aa]", "a[aa][aa] [aa]"), ("aaaa[aa]", "[aa][aa][aa]"), ("ü[ü]üü", "[ü][ü][ü][ü]")] {
        let mut document = doc(before);
        for _ in 0..3 { document.select_next(); }
        assert_eq!(show(&document), after, "{before}");
    }
}

#[test]
fn selecting_the_next_word_takes_whole_words() {
    let code = "|i = 0\nwhile i < n:\n    if i in seen_i: i += 1";
    let mut document = doc(code);
    for _ in 0..4 { document.select_next(); }
    assert_eq!(show(&document), "[i] = 0\nwhile [i] < n:\n    if [i] in seen_i: [i] += 1");
    // There are no more.
    document.select_next();
    assert_eq!(document.selections().len(), 4);
    document.insert("k");
    assert_eq!(text(&document), "k = 0\nwhile k < n:\n    if k in seen_i: k += 1");
    // The first ones, around from the end.
    let mut document = doc("n in n; an|");
    for _ in 0..3 { document.select_next(); }
    assert_eq!(show(&document), "n in n; [an]");
    let mut document = doc("n in n; |n");
    for _ in 0..3 { document.select_next(); }
    assert_eq!(show(&document), "[n] in [n]; [n]");
    // Selected by hand, or changed since: found anywhere.
    let mut document = doc("[i] if");
    document.select_next();
    assert_eq!(show(&document), "[i] [i]f");
    let mut document = doc("|i if");
    document.select_next();
    document.set_selections(vec![Selection { anchor: 0, head: 1 }]);
    document.select_next();
    assert_eq!(show(&document), "[i] [i]f");
}

#[test]
fn cutting_lines() {
    for (before, after) in [
        ("one\nt|wo\nthree", "one\n|three"),
        ("|one\ntwo", "|two"),
        ("one\ntwo|", "one\n|"),
        ("o|n|e\r\ntwo\r\nthre|e", "|two\r\n|"),
        ("o[n]e\ntw|o", "o|e\ntw|o"),
        ("|", "|"),
    ] {
        let mut document = doc(before);
        document.cut();
        assert_eq!(show(&document), after);
        document.undo();
        assert_eq!(show(&document), before);
    }
    // Each one can be undone by itself.
    let mut document = doc("one\n[two]\nthree");
    document.cut();
    document.delete(Motion::Left);
    document.undo();
    assert_eq!(show(&document), "one\n|\nthree");
    let mut document = doc("one = 12|\ntwo");
    document.delete(Motion::Left);
    document.cut();
    document.undo();
    assert_eq!(show(&document), "one = 1|\ntwo");
    let mut document = doc("|one\ntwo\nthree");
    document.cut();
    document.cut();
    document.undo();
    assert_eq!(show(&document), "|two\nthree");
}

#[test]
fn copied_lines_are_pasted_as_lines() {
    for (before, lines, after) in [
        ("one\n  tw|o", "  x\n", "one\n  x\n  tw|o"),
        ("one|", "x\n", "x\none|"),
        ("|one\ntwo", "x\n", "x\n|one\ntwo"),
        ("one\r\nt|wo", "x\n", "one\r\nx\r\nt|wo"),
        // One for each, or all of them for each. Two cursors in one line get it once.
        ("a|\nb|", "x\ny\n", "x\na|\ny\nb|"),
        ("a|\nb|", "x\n", "x\na|\nx\nb|"),
        ("a|b|\nc", "x\n", "x\na|b|\nc"),
        // What's selected is replaced.
        ("a[b]c", "x\n", "ax\n|c"),
    ] {
        let mut document = doc(before);
        document.paste_lines(lines);
        assert_eq!(show(&document), after);
        document.undo();
        assert_eq!(show(&document), before);
    }
}

#[test]
fn cursors_that_meet_become_one() {
    let mut document = doc("a|b|c");
    document.delete(Motion::Left);
    assert_eq!(show(&document), "|c");
}

#[test]
fn moving() {
    let mut document = doc("  let x|_1 = 🇬🇧e\u{301};");
    document.move_all(Motion::WordRight, false);
    assert_eq!(show(&document), "  let x_1| = 🇬🇧e\u{301};");
    document.move_all(Motion::WordLeft, true);
    assert_eq!(document.slice(document.selections()[0].range()), "x_1");
    document.move_all(Motion::LineStart, false);
    assert_eq!(document.selections()[0].head, 2);
    document.move_all(Motion::LineStart, false);
    assert_eq!(document.selections()[0].head, 0);
    document.move_all(Motion::LineEnd, false);
    for expected in ["🇬🇧e\u{301}|;", "🇬🇧|e\u{301};", "|🇬🇧e\u{301};"] {
        document.move_all(Motion::Left, false);
        assert!(show(&document).ends_with(expected), "{}", show(&document));
    }
}

#[test]
fn line_start_with_many_cursors_in_a_line() {
    for (before, after) in [(" \t é|", " \t |é"), ("a\n  |\r\nb", "a\n|  \r\nb"), ("a\n | \r\n  b", "a\n  |\r\n  b"), ("|", "|")] {
        let mut document = doc(before);
        document.move_all(Motion::LineStart, false);
        assert_eq!(show(&document), after, "{before:?}");
    }
    // Copying the line for each of them would take minutes.
    let (item, count) = ("{\"name\": \"some value here\", \"n\": 12345},", 100_000);
    let mut document = Document::new(&format!("  {}", item.repeat(count)));
    let cursors: Vec<_> = (1..=count).map(|i| Selection::cursor(2 + i * item.len())).collect();
    document.set_selections(cursors.clone());
    let started = std::time::Instant::now();
    document.move_all(Motion::LineStart, false);
    assert!(started.elapsed().as_secs() < 30, "{:?}", started.elapsed());
    assert_eq!(document.selections(), [Selection::cursor(2)]);
    document.set_selections(cursors);
    let started = std::time::Instant::now();
    document.delete(Motion::LineStart);
    assert!(started.elapsed().as_secs() < 30, "{:?}", started.elapsed());
    assert_eq!(show(&document), "  |");
    // Nor may its indentation be read again for each of them.
    for delete in [false, true] {
        let mut document = Document::new(&format!("x\n{}y", " ".repeat(count)));
        document.set_selections((0..count).map(|i| Selection::cursor(2 + i)).collect());
        let started = std::time::Instant::now();
        if delete { document.delete(Motion::LineStart) } else { document.move_all(Motion::LineStart, false) }
        assert!(started.elapsed().as_secs() < 2, "{:?}", started.elapsed());
        assert_eq!(show(&document), if delete { "x\n| y".into() } else { format!("x\n{}|y", " ".repeat(count)) });
    }
    // Each line has its own.
    let mut document = doc("  a|\n    b| c|\n|  d");
    document.move_all(Motion::LineStart, false);
    assert_eq!(show(&document), "  |a\n    |b c\n  |d");
}

#[test]
fn words_keep_their_accents() {
    // An accent, vowel signs and joiners of their own, which belong to the letter before them.
    for word in ["cafe\u{301}s", "re\u{301}sume\u{301}", "नमस्ते", "می\u{200c}خواهم"] {
        let text = format!("a {word} = 1");
        let (start, end) = (2, 2 + word.len());
        let document = Document::new(&text);
        for at in start..=end {
            assert_eq!(document.word_at(document.floor(at)), start..end, "{word} at {at}");
        }
        let after = |at: usize, motion: Motion| {
            let mut document = Document::new(&text);
            document.set_selections(vec![Selection::cursor(at)]);
            document.delete(motion);
            self::text(&document)
        };
        assert_eq!([after(end, Motion::WordLeft), after(start, Motion::WordRight)], ["a  = 1"; 2], "{word}");
    }
    // From inside a letter, it goes to the end of the word too.
    let mut document = Document::new("e\u{301}t x");
    document.set_selections(vec![Selection::cursor(1)]);
    document.move_all(Motion::WordRight, false);
    assert_eq!(document.selections()[0].head, 4);
    let family = "👨\u{200d}👩\u{200d}👧🇬🇧";
    let mut document = Document::new(&format!("a{family}b"));
    document.set_selections(vec![Selection::cursor(1)]);
    document.move_all(Motion::WordRight, false);
    assert_eq!(document.selections()[0].head, 1 + family.len());
    document.move_all(Motion::WordLeft, false);
    assert_eq!(document.selections()[0].head, 1);
}

#[test]
fn tab_lines_up_with_what_the_text_becomes() {
    // An accent of what was replaced ends up on the last space before it.
    for (before, after) in [("[x]\u{301}a[x]", "    |\u{301}a   |"), ("a[e]\u{301}X[Y]", "a   |\u{301}X   |"), ("e|\u{301}|b", "e   |\u{301}    |b"), ("\u{301}|b", "\u{301}   |b")] {
        let mut document = doc(before);
        document.insert_to_step(4);
        assert_eq!(show(&document), after, "{before:?}");
    }
    let mut rng = Rng(7);
    for _ in 0..3000 {
        let text: String = (0..12).map(|_| ["x", " ", "\t", "\n", "\u{301}", "🇬", "👨", "\u{200d}"][rng.below(8)]).collect();
        let mut document = Document::new(&text);
        document.set_selections((0..4).map(|_| {
            let at = rng.below(text.len() + 1);
            Selection { anchor: at, head: at + rng.below(3) }
        }).collect());
        document.insert_to_step(4);
        for cursor in document.selections() {
            let before = document.slice(document.line_start(document.line_of(cursor.head))..cursor.head);
            let column: usize = before.graphemes(true).map(|shown| if shown == "\t" { 4 } else { 1 }).sum();
            assert_eq!(column % 4, 0, "{text:?} {before:?}");
        }
    }
}

#[test]
fn deleting_from_inside_a_letter_takes_all_of_it() {
    let after = |motion: Motion| {
        let mut document = Document::new("a cafe\u{301}s x");
        document.set_selections(vec![Selection::cursor(6)]);
        document.delete(motion);
        show(&document)
    };
    assert_eq!([Motion::WordRight, Motion::WordLeft].map(after), ["a caf| x", "a |s x"]);
    assert_eq!([Motion::Left, Motion::Right].map(after), ["a caf|s x"; 2]);
    assert_eq!([Motion::LineEnd, Motion::LineStart].map(after), ["a caf|", "|s x"]);
}

#[test]
fn words_with_many_cursors() {
    // The same as each of them by itself.
    let text = "ab  cafe\u{301}s\t(🇬🇧)\r\n\n  नमस्ते, _x9== \u{a0}漢字 \u{301}y ".repeat(2);
    let mut rng = Rng(7);
    for _ in 0..300 {
        let heads: Vec<usize> = (0..8).map(|_| rng.below(text.len() + 1)).collect();
        let motion = [Motion::WordLeft, Motion::WordRight][rng.below(2)];
        let after = |heads: &[usize], motion: Option<Motion>| {
            let mut document = Document::new(&text);
            document.set_selections(heads.iter().map(|at| Selection::cursor(*at)).collect());
            if let Some(motion) = motion { document.move_all(motion, false) } else { document.select_next() }
            document.selections().to_vec()
        };
        for motion in [Some(motion), None] {
            let mut single: Vec<Selection> = heads.iter().flat_map(|at| after(&[*at], motion)).collect();
            single.sort_by_key(|selection| (selection.anchor, selection.head));
            single.dedup();
            if motion.is_none() {
                // A cursor at the end of a word is part of the word when both are there.
                let mut document = Document::new(&text);
                document.set_selections(single);
                single = document.selections().to_vec();
            }
            assert_eq!(after(&heads, motion), single, "{heads:?} {motion:?}");
        }
    }
    // Going through a long one again for each of them would take minutes.
    let count = 100_000;
    for one in ["x", " "] {
        let mut document = Document::new(&format!("a {}", one.repeat(count)));
        let cursors: Vec<_> = (0..=count).map(|i| Selection::cursor(2 + i)).collect();
        let started = std::time::Instant::now();
        for motion in [Motion::WordLeft, Motion::WordRight] {
            document.set_selections(cursors.clone());
            document.move_all(motion, false);
            document.set_selections(cursors.clone());
            document.delete(motion);
            document.undo();
        }
        document.set_selections(cursors);
        document.select_next();
        assert!(started.elapsed().as_secs() < 5, "{:?}", started.elapsed());
    }
}

#[test]
fn up_and_down_remember_the_column() {
    let mut document = doc("abcdef|\nab\nabcdef");
    document.move_all(Motion::Down, false);
    assert_eq!(show(&document), "abcdef\nab|\nabcdef");
    document.move_all(Motion::Down, false);
    assert_eq!(show(&document), "abcdef\nab\nabcdef|");
    // Cursors that are added do too, and so does moving all of them afterwards.
    let mut document = doc("abcdef|\nab\n\nabcdef\nabcdef");
    for _ in 0..3 { document.add_cursor(true); }
    assert_eq!(show(&document), "abcdef|\nab|\n|\nabcdef|\nabcdef");
    document.move_all(Motion::Down, false);
    assert_eq!(show(&document), "abcdef\nab|\n|\nabcdef|\nabcdef|");
    let mut document = doc("abcdef\nab\nabc[def]");
    for _ in 0..2 { document.add_cursor(false); }
    assert_eq!(show(&document), "abcdef|\nab|\nabc[def]");
}

#[test]
fn up_and_down_with_many_cursors_in_a_line() {
    // The same as each of them by itself.
    let line = "aé漢🇬🇧e\u{301}\tb".repeat(3);
    let text = format!("{line}\nab\n\n{line}{line}\nabc\n{line}");
    let mut rng = Rng(7);
    for _ in 0..300 {
        let heads: Vec<usize> = (0..8).map(|_| rng.below(text.len() + 1)).collect();
        let motion = [Motion::Up, Motion::Down, Motion::Rows(2), Motion::Rows(-3)][rng.below(4)];
        let after = |heads: &[usize]| {
            let mut document = Document::new(&text);
            document.set_selections(heads.iter().map(|at| Selection::cursor(*at)).collect());
            document.move_all(motion, false);
            document.selections().to_vec()
        };
        let mut single: Vec<Selection> = heads.iter().flat_map(|at| after(&[*at])).collect();
        single.sort_by_key(|cursor| cursor.head);
        single.dedup();
        assert_eq!(after(&heads), single, "{heads:?} {motion:?}");
    }
    // Columns that were remembered can be in any order.
    let mut document = doc("abcdef|\nab|\nabcdef");
    document.move_all(Motion::Rows(5), false);
    assert_eq!(show(&document), "abcdef\nab\nab|cdef|");
    // Reading the line again for each of them would take many minutes.
    let count = 40_000;
    let mut document = Document::new(&format!("{0}\n{0}", "{\"n\": 1},".repeat(count)));
    document.set_selections((1..=count).map(|i| Selection::cursor(i * 9)).collect());
    let started = std::time::Instant::now();
    document.move_all(Motion::Down, false);
    assert!(started.elapsed().as_secs() < 30, "{:?}", started.elapsed());
    assert_eq!(document.selections()[count - 1], Selection::cursor(document.len()));
    assert_eq!(document.selections()[0], Selection::cursor(count * 9 + 1 + 9));
}

#[test]
fn newline_keeps_indentation_and_line_endings() {
    let mut document = doc("a\r\n    b|");
    document.newline();
    assert_eq!(show(&document), "a\r\n    b\r\n    |");
    let mut document = doc("a|\r\nb");
    document.newline();
    assert_eq!(show(&document), "a\r\n|\r\nb");
}

#[test]
fn undo_during_a_save_is_still_unsaved() {
    let mut document = doc("|A");
    document.insert("B");
    let saving = document.begin_save();
    document.undo();
    document.mark_saved(saving);
    assert!(document.is_modified(), "the file has BA, but the screen shows A");
    document.redo();
    assert!(!document.is_modified());
    document.insert("C");
    document.undo();
    assert!(!document.is_modified());
}

#[test]
fn modified_state_follows_saves_and_undo() {
    let mut document = doc("|");
    assert!(!document.is_modified());
    document.insert("a");
    let saved = document.begin_save();
    document.mark_saved(saved);
    document.insert("b");
    assert!(document.is_modified());
    document.undo();
    assert!(!document.is_modified(), "typing after a save must be its own undo step");
    document.undo();
    assert!(document.is_modified());
    document.insert("c");
    assert!(document.is_modified(), "same undo depth as the save, but different text");
}

#[test]
fn positions_use_utf16() {
    let document = Document::new("a🙂b\r\nc");
    assert_eq!(document.position(5), Position { line: 0, utf16: 3 });
    assert_eq!(document.offset(Position { line: 0, utf16: 3 }), 5);
    assert_eq!(document.offset(Position { line: 0, utf16: 99 }), 6);
    assert_eq!(document.offset(Position { line: 9, utf16: 0 }), 9);
    // A server's changes can start or end inside a Windows line ending.
    let windows = Document::new("ab\r\ncd");
    let offsets = |line, utf16| (windows.offset(Position { line, utf16 }), windows.offset_in_ending(Position { line, utf16 }));
    assert_eq!([offsets(0, 2), offsets(0, 3), offsets(0, 4), offsets(1, 9), offsets(9, 0)], [(2, 2), (2, 3), (2, 3), (6, 6), (6, 6)]);
}

#[test]
fn typing_with_very_many_cursors() {
    let count = 100_000;
    let mut document = Document::new(&"a\n".repeat(count));
    document.set_selections((0..count).map(|i| Selection { anchor: i * 2, head: i * 2 + 1 }).collect());
    let started = std::time::Instant::now();
    document.insert("bc");
    // Looking at every edit for every cursor would take far longer, even more so without optimisation.
    let limit = if cfg!(debug_assertions) { 30 } else { 5 };
    assert!(started.elapsed().as_secs() < limit, "{:?}", started.elapsed());
    assert_eq!(text(&document), "bc\n".repeat(count));
    assert_eq!(document.selections()[count - 1], Selection::cursor(count * 3 - 1));
}

#[test]
fn moving_lines() {
    let mut document = doc("one\nt|wo\nthree");
    document.move_lines(false);
    assert_eq!(show(&document), "t|wo\none\nthree");
    document.move_lines(false);
    assert_eq!(show(&document), "t|wo\none\nthree", "already at the top");
    document.move_lines(true);
    document.move_lines(true);
    assert_eq!(show(&document), "one\nthree\nt|wo");
    document.move_lines(true);
    assert_eq!(show(&document), "one\nthree\nt|wo", "already at the bottom");
    document.undo();
    assert_eq!(show(&document), "one\nt|wo\nthree");
    // Several lines, several cursors, Windows line endings and other alphabets.
    let mut document = doc("a\r\n[b\r\nc]\r\n漢\r\ne|\r\nf");
    document.move_lines(true);
    assert_eq!(show(&document), "a\r\n漢\r\n[b\r\nc]\r\nf\r\ne|");
    document.move_lines(false);
    assert_eq!(show(&document), "a\r\n[b\r\nc]\r\n漢\r\ne|\r\nf");
}

/// Types into a document as the editor does. `⏎` is Enter and `⌫` is Backspace.
fn typing(start: &str, keys: &str, language: Indent) -> String {
    let mut document = doc(start);
    for key in keys.chars() {
        match key {
            '⏎' => document.newline_as(language, "    "),
            '⌫' => document.backspace("    "),
            key => {
                let key = key.to_string();
                if !document.type_aligned(&key, language) {
                    document.insert(&key);
                }
            }
        }
    }
    show(&document)
}

#[test]
fn python_indents_itself() {
    let solution = "def two_sum(numbers, target):⏎seen = {}⏎for i, n in enumerate(numbers):⏎if target - n in seen:  # found⏎return [seen[target - n], i]⏎seen[n] = i⏎⌫return []⏎⏎x = 1";
    assert_eq!(typing("|", solution, Indent::Python),
        "def two_sum(numbers, target):\n    seen = {}\n    for i, n in enumerate(numbers):\n        if target - n in seen:  # found\n            return [seen[target - n], i]\n        seen[n] = i\n    return []\n\nx = 1|");
    let branches = "while a:⏎if b:⏎x = 1⏎elif c:⏎x = 2⏎else:⏎try:⏎x()⏎except E:⏎break⏎finally:⏎y()";
    assert_eq!(typing("|", branches, Indent::Python),
        "while a:\n    if b:\n        x = 1\n    elif c:\n        x = 2\n    else:\n        try:\n            x()\n        except E:\n            break\n        finally:\n            y()|");
    for (keys, expected) in [
        ("x = [⏎1,⏎2,⏎]", "x = [\n    1,\n    2,\n]|"),
        ("f(a, {'b':⏎", "f(a, {'b':\n|"),
        ("x = 'a:'⏎y", "x = 'a:'\ny|"),
        ("# note:⏎y", "# note:\ny|"),
        ("returned = 1⏎y", "returned = 1\ny|"),
        ("if a:⏎x = b if c else d⏎y", "if a:\n    x = b if c else d\n    y|"),
        ("if a:⏎return (1 +⏎", "if a:\n    return (1 +\n    |"),
    ] {
        assert_eq!(typing("|", keys, Indent::Python), expected, "{keys}");
    }
    assert_eq!(typing("f(|)", "⏎1", Indent::Python), "f(\n    1|\n)");
    assert_eq!(typing("  |  |", "⏎", Indent::Python).matches('|').count(), 2, "two cursors on a blank line");
}

#[test]
fn braces_indent_themselves() {
    let code = "int f(int a) {⏎if (a) { // {⏎return 1;⏎}⏎switch (a) {⏎case 1:⏎x();⏎}⏎}⏎int b;";
    assert_eq!(typing("|", code, Indent::Braces),
        "int f(int a) {\n    if (a) { // {\n        return 1;\n    }\n    switch (a) {\n        case 1:\n            x();\n    }\n}\nint b;|");
    assert_eq!(typing("  void f() {|}", "⏎x;", Indent::Braces), "  void f() {\n      x;|\n  }");
    assert_eq!(typing("a\r\nf() {|\r\n", "⏎", Indent::Braces), "a\r\nf() {\r\n    |\r\n");
}

#[test]
fn text_isnt_mistaken_for_code() {
    // In strings and comments that go on over several lines, spaces are yours.
    let string = "x = \"\"\"\n    (\n        |\n\"\"\"";
    assert_eq!(typing(string, ")", Indent::Python), string.replace('|', ")|"));
    assert_eq!(typing("x = \"\"\"\nnote:|\n\"\"\"", "⏎", Indent::Python), "x = \"\"\"\nnote:\n|\n\"\"\"");
    assert_eq!(typing("/* if (\n   {|\n*/", "⏎", Indent::Braces), "/* if (\n   {\n   |\n*/");
    assert_eq!(typing("void f() { /* note */|", "⏎", Indent::Braces), "void f() { /* note */\n    |");
    assert_eq!(typing("int a = 1'000; if (x) {|", "⏎", Indent::Braces), "int a = 1'000; if (x) {\n    |");
    let raw = "auto s = R\"tag(\n    (\n        |\n)tag\";";
    assert_eq!(typing(raw, ")", Indent::Braces), raw.replace('|', ")|"));
    assert_eq!(typing("auto s = R\"(\n)x\n)\"; f() {|", "⏎", Indent::Braces), "auto s = R\"(\n)x\n)\"; f() {\n    |");
    // The longest name there can be, and what only starts like a raw string.
    assert_eq!(typing("f(R\"0123456789abcdef(\n)x\n)0123456789abcdef\", {|", "⏎", Indent::Braces), "f(R\"0123456789abcdef(\n)x\n)0123456789abcdef\", {\n    |");
    // The name can have a quote in it.
    let raw = "auto s = R\"\"(\n    (\n        |\n)\"\";";
    assert_eq!(typing(raw, ")", Indent::Braces), raw.replace('|', ")|"));
    assert_eq!(typing("R\"\" (x) {|", "⏎", Indent::Braces), "R\"\" (x) {\n    |");
    assert_eq!(typing("x = \"\"\"\n        |\n\"\"\"", "⏎", Indent::Python), "x = \"\"\"\n        \n        |\n\"\"\"");
    assert_eq!(typing("void f() {\n    use(0xFF'FFFF);\n    |", "}", Indent::Braces), "void f() {\n    use(0xFF'FFFF);\n}|");
    assert_eq!(typing("void f() {\n    use(L'(');\n    |", "}", Indent::Braces), "void f() {\n    use(L'(');\n}|");
    // Brackets in them don't count when looking for the one to line up with.
    assert_eq!(typing("f(\n    \"\"\"1) one\n    2) two\"\"\",\n    |", ")", Indent::Python), "f(\n    \"\"\"1) one\n    2) two\"\"\",\n)|");
    assert_eq!(typing("def f():\n    \"\"\"What it does:\"\"\"|", "⏎", Indent::Python), "def f():\n    \"\"\"What it does:\"\"\"\n    |");
    assert_eq!(typing("elif a == \"b|", ":", Indent::Python), "elif a == \"b:|");
}

#[test]
fn else_finds_the_block_that_still_needs_one() {
    let nested = "if a:\n    if b:\n        x\n    else:\n        y\n        |";
    assert_eq!(typing(nested, "else:", Indent::Python), "if a:\n    if b:\n        x\n    else:\n        y\nelse:|");
    let tried = "try:\n    if a:\n        x\n    else:\n        y\n        |";
    assert_eq!(typing(tried, "except:", Indent::Python), "try:\n    if a:\n        x\n    else:\n        y\nexcept:|");
    let all = "try:\n    x\nexcept E:\n    y\nelse:\n    z\n    |";
    assert_eq!(typing(all, "finally:", Indent::Python), "try:\n    x\nexcept E:\n    y\nelse:\n    z\nfinally:|");
    let between = "if a:\n    if b:\n        x\n    y()\n    |";
    assert_eq!(typing(between, "else:", Indent::Python), "if a:\n    if b:\n        x\n    y()\nelse:|");
    let done = "if a:\n    if b:\n        x\n    if c:\n        y\n    else:\n        z\n        |";
    assert_eq!(typing(done, "else:", Indent::Python), "if a:\n    if b:\n        x\n    if c:\n        y\n    else:\n        z\nelse:|");
    let long = "if f(\n    a,\n):\n    x\n    |";
    assert_eq!(typing(long, "else:", Indent::Python), "if f(\n    a,\n):\n    x\nelse:|");
    let twice = "if a:\n    x\nelse:\n    y\nif b:\n    z\n    |";
    assert_eq!(typing(twice, "else:", Indent::Python), "if a:\n    x\nelse:\n    y\nif b:\n    z\nelse:|");
}

#[test]
fn several_cursors_line_up_too() {
    assert_eq!(typing("f() {\n    |\n\ng() {\n    |", "}", Indent::Braces), "f() {\n}|\n\ng() {\n}|");
    assert_eq!(typing("if a:\n    x\n    |\nif b:\n    y\n    |", "else:", Indent::Python), "if a:\n    x\nelse:|\nif b:\n    y\nelse:|");
    // One of them has nothing to line up with.
    assert_eq!(typing("    |\ng() {\n    |", "}", Indent::Braces), "    }|\ng() {\n}|");
}

#[test]
fn indentation_details() {
    assert_eq!(typing("        |x", "⌫", Indent::Python), "    |x");
    assert_eq!(typing("      |x", "⌫⌫", Indent::Python), "|x");
    assert_eq!(typing("    a |", "⌫", Indent::Python), "    a|");
    assert_eq!(typing("    |", "⏎", Indent::Python), "\n    |", "no spaces are left behind");
    assert_eq!(typing("note:|", "⏎", Indent::Keep), "note:\n|");
    assert_eq!(typing("if a:|\nif b:|", "⏎x", Indent::Python), "if a:\n    x|\nif b:\n    x|");
    let mut document = doc("if a:|");
    document.newline_as(Indent::Python, "    ");
    document.undo();
    assert_eq!(show(&document), "if a:|");
}
