//! JSON files that people edit: with comments, trailing commas, and a layout worth keeping.

use serde_json::Value;

/// Replaces comments with spaces, so everything else stays exactly where it was.
pub fn blank_comments(text: &str) -> String {
    let mut out = String::with_capacity(text.len());
    let mut chars = text.chars().peekable();
    let blank = |out: &mut String, c: char| match c {
        '\n' => out.push('\n'),
        c => out.extend(std::iter::repeat_n(' ', c.len_utf8())),
    };
    while let Some(c) = chars.next() {
        match c {
            '"' => {
                out.push(c);
                while let Some(c) = chars.next() {
                    out.push(c);
                    match c {
                        '\\' => out.extend(chars.next()),
                        '"' => break,
                        _ => {}
                    }
                }
            }
            '/' if chars.peek() == Some(&'/') => {
                blank(&mut out, c);
                while let Some(c) = chars.next_if(|c| *c != '\n') {
                    blank(&mut out, c);
                }
            }
            '/' if chars.peek() == Some(&'*') => {
                blank(&mut out, c);
                blank(&mut out, chars.next().unwrap());
                let mut last = ' ';
                for c in chars.by_ref() {
                    blank(&mut out, c);
                    if last == '*' && c == '/' {
                        break;
                    }
                    last = c;
                }
            }
            c => out.push(c),
        }
    }
    out
}

/// Turns JSON with comments and trailing commas into plain JSON, keeping every position.
pub fn strip_comments(text: &str) -> String {
    let mut out = blank_comments(text);
    let commas: Vec<usize> = structure(&out)
        .windows(2)
        .filter(|pair| pair[0].1 == b',' && matches!(pair[1].1, b']' | b'}'))
        .map(|pair| pair[0].0)
        .collect();
    for at in commas {
        out.replace_range(at..at + 1, " ");
    }
    out
}

/// Everything outside strings that isn't a space, with where it is. A string counts as one item.
pub fn structure(blanked: &str) -> Vec<(usize, u8)> {
    let (bytes, mut found, mut at) = (blanked.as_bytes(), vec![], 0);
    while at < bytes.len() {
        if !bytes[at].is_ascii_whitespace() {
            found.push((at, bytes[at]));
        }
        if bytes[at] == b'"' {
            at += 1;
            while at < bytes.len() && bytes[at] != b'"' {
                at += if bytes[at] == b'\\' { 2 } else { 1 };
            }
        }
        at += 1;
    }
    found
}

/// Reads a file that holds one object. An empty file counts as an empty object.
pub fn object(text: &str) -> Result<serde_json::Map<String, Value>, String> {
    if text.trim().is_empty() {
        return Ok(Default::default());
    }
    match serde_json::from_str(&strip_comments(text)) {
        Ok(Value::Object(object)) => Ok(object),
        Ok(_) => Err("the file must look like { ... }".into()),
        Err(error) => Err(format!("line {}: {error}", error.line())),
    }
}

/// Changes, adds or removes one entry of an object, leaving everything else as it is.
/// The text must be a valid object.
pub fn set(text: &str, key: &str, value: Option<&Value>) -> String {
    let (mut text, mut left) = set_one(text, key, value);
    // The same name can be there more than once. Removing one moves the others.
    while left > 0 {
        (text, left) = set_one(&text, key, value);
    }
    text
}

/// Also returns how many entries are still to be removed.
fn set_one(text: &str, key: &str, value: Option<&Value>) -> (String, usize) {
    let blanked = blank_comments(text);
    let items = structure(&blanked);
    let end_of = |at: usize| {
        let bytes = blanked.as_bytes();
        if bytes[at] != b'"' {
            return at + 1;
        }
        let mut end = at + 1;
        while bytes[end] != b'"' {
            end += if bytes[end] == b'\\' { 2 } else { 1 };
        }
        end + 1
    };
    // Each entry at the top level: where it starts, where its value is, and its comma.
    let (mut entries, mut depth, mut start) = (vec![], 0, None);
    let (mut value_start, mut last) = (0, 0);
    let mut close = text.len();
    for (at, c) in items {
        let ends = depth == 1 && matches!(c, b',' | b'}');
        if ends && let Some(from) = start.take() {
            entries.push((from, value_start..last, (c == b',').then_some(at)));
        }
        match c {
            b'{' | b'[' => depth += 1,
            b'}' | b']' => {
                depth -= 1;
                if depth == 0 {
                    close = at;
                }
            }
            b'"' if depth == 1 && start.is_none() => (start, value_start) = (Some(at), 0),
            _ => {}
        }
        if value_start == 0 && start.is_some_and(|start| at > end_of(start)) && c != b':' {
            value_start = at;
        }
        // The value can directly follow the colon, with nothing in between.
        if c == b':' && depth == 1 && value_start == 0 {
            value_start = at + 1 + blanked[at + 1..].len() - blanked[at + 1..].trim_start().len();
        }
        last = end_of(at);
    }
    let named = |from: usize| serde_json::from_str::<String>(&text[from..end_of(from)]).is_ok_and(|name| name == key);
    let mut text = text.to_string();
    let count = entries.len();
    let found: Vec<usize> = (0..count).filter(|i| named(entries[*i].0)).collect();
    match (found.last(), value) {
        // Of two with the same name, the last one counts.
        (Some(i), Some(value)) => text.replace_range(entries[*i].1.clone(), &value.to_string()),
        (None, Some(value)) => {
            let entry = format!("  {}: {value}\n", Value::from(key));
            let line = text[..close].rfind('\n').map_or(0, |at| at + 1);
            if text[line..close].trim().is_empty() && line > 0 {
                text.insert_str(line, &entry);
            } else {
                text.insert_str(close, &format!("\n{entry}"));
            }
            if let Some((_, value, None)) = entries.last() {
                text.insert(value.end, ',');
            }
        }
        (Some(i), None) => {
            let (from, value, comma) = &entries[*i];
            let (mut from, mut to) = (*from, value.end);
            match comma {
                Some(at) if text[to..*at].trim().is_empty() => to = at + 1,
                Some(at) => text.replace_range(*at..at + 1, " "),
                None => {
                    if let Some((_, _, Some(at))) = i.checked_sub(1).map(|before| &entries[before]) {
                        text.replace_range(*at..at + 1, " ");
                    }
                }
            }
            let line = text[..from].rfind('\n').map_or(0, |at| at + 1);
            let next = text[to..].find('\n').map_or(text.len(), |at| to + at + 1);
            if text[line..from].trim().is_empty() && text[to..next].trim().is_empty() {
                (from, to) = (line, next);
            }
            text.replace_range(from..to, "");
            return (text, found.len() - 1);
        }
        (None, None) => {}
    }
    (text, 0)
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    #[test]
    fn changing_one_entry_keeps_the_rest() {
        let text = "// top\n{\n  \"a\": 1, // first\n  \"b\" : { \"a\": [1, \"}\"] } /* why */,\n  \"c\":\"x\"\n}\n// end\n";
        assert_eq!(set(text, "a", Some(&json!(22))), text.replace("1, // first", "22, // first"));
        assert_eq!(set(text, "c", Some(&json!("漢"))), text.replace("\"x\"", "\"漢\""));
        assert_eq!(set(text, "d", Some(&json!(true))), text.replace("\"x\"\n", "\"x\",\n  \"d\": true\n"));
        for (key, left) in [("a", vec!["b", "c"]), ("b", vec!["a", "c"]), ("c", vec!["a", "b"]), ("none", vec!["a", "b", "c"])] {
            let changed = set(text, key, None);
            assert_eq!(object(&changed).unwrap().keys().collect::<Vec<_>>(), left, "{changed}");
            assert!(changed.contains("// top") && changed.contains("// end"));
        }
        assert_eq!(object(&set("{}", "a", Some(&json!([1])))).unwrap()["a"], json!([1]));
        assert_eq!(object(&set("{ \"a\":1, \"a\":2 }", "a", Some(&json!(3)))).unwrap()["a"], 3);
        assert!(object(&set("{ \"a\":1, \"a\":2, }", "a", None)).unwrap().is_empty());
        // The same name twice, with the comma on the next line.
        assert!(object(&set("{\n  \"a\": 1\n  , \"a\": 2\n}", "a", None)).unwrap().is_empty());
        assert!(object("[1]").is_err() && object("{").is_err());
    }

    #[test]
    fn many_changes_in_a_row_stay_valid() {
        let mut text = "{ \"k0\":-1.5e3, /* x */ \"k1\" : \"\\\"}\", // y\n}".to_string();
        let mut expected = object(&text).unwrap();
        let mut random = 7usize;
        let mut below = |n: usize| { random = random.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407); (random >> 33) % n };
        for _ in 0..3000 {
            let key = format!("k{}", below(6));
            let value = [json!(1), json!("a,}\""), json!({ "k0": [1, 2] }), json!(null), json!([])][below(5)].clone();
            let value = (below(3) > 0).then_some(value);
            text = set(&text, &key, value.as_ref());
            match value { Some(value) => { expected.insert(key, value); } None => { expected.remove(&key); } }
            assert_eq!(object(&text).as_ref(), Ok(&expected), "{text}");
        }
        // Names that are there several times, in any layout.
        for _ in 0..3000 {
            let gap = |n: usize| ["", " ", "\n", " // x\n", "\n  /* , */ "][n];
            let mut text = format!("{{{}", gap(below(5)));
            for i in 0..4 {
                let comma = if i > 0 { "," } else { "" };
                text += &format!("{}{comma}{}\"k{}\":{}{i}", gap(below(5)), gap(below(5)), below(2), gap(below(5)));
            }
            text += &format!("{}}}", gap(below(5)));
            let mut expected = object(&text).unwrap();
            expected.remove("k0");
            let changed = set(&text, "k0", None);
            assert_eq!(object(&changed), Ok(expected), "{text}\nbecame\n{changed}");
        }
    }
}
