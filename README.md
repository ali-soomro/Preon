# Preon

A small, native code editor for interview practice. Pick a problem, write your answer, press ⌘B and see which tests pass. There's no browser inside: it's written in Rust and drawn with [GPUI](https://www.gpui.rs).

A preon is a theoretical particle smaller than an atom. The name is a play on Atom, the editor.

> Preon runs on macOS for now.

## What it does

- **Practice problems:** 177 of them in two lists, Grind 75 and Top 150, each in Python and C++, with your progress in both. **Start over** resets a problem and keeps your old answer.
- **A test runner:** ⌘B runs the tests for a Python or C++ file, and shows the code of a failing one with what it got and expected. Each problem has dozens of tests, kept in a file of their own so your answer's file stays short.
- **Language support:** errors, completion, go to definition, rename and formatting, through clangd, Pyright and Ruff.
- **Editing:** several cursors, find and replace, auto indent, syntax colours, and going to any file, symbol or line.
- **Sync:** settings, themes and shortcuts, through a private Git repository of your own.
- **Picking up where you left off:** open tabs and unsaved text come back after quitting. They're also saved about once a second while you type, so a crash costs you a moment's work at most.

## Run it

You need [Rust](https://rustup.rs), Apple's command line tools and Python 3.

```sh
git clone https://github.com/ali-soomro/preon.git
cd preon
./mac/make-app.sh
```

That builds Preon and puts it in the Applications folder inside your home folder. `cargo run --release -p editor` runs it without installing.

These are optional:

- **C++ support** uses `clangd`, which comes with Apple's tools.
- **Python support** uses Pyright: `npm install --prefix ~/.local/share/preon/servers pyright`
- **Formatting Python** uses [Ruff](https://docs.astral.sh/ruff/): `brew install ruff`
- **Sync** uses GitHub's `gh` tool, signed in.

Your answers are kept in `~/dsa-practice`, and the tests in the `tests` folder inside it. You can add your own at the end of a test file.

## Shortcuts

| Keys | |
|---|---|
| ⌘L | Problems. There, ⇥ switches between the lists and ⇧⇥ between Python and C++ |
| ⌘B | Run the tests |
| `` ` `` or ⌘J | Show or hide the results |
| ⌘P, ⌘T, ⌘G | Go to a file, symbol or line |
| ⇧⌘P | Every command |
| ⌘D | Select the next match too |
| ⌘, | Settings |

They can be changed under Settings, except for `` ` ``. In comments, strings and other kinds of files, that key types as usual.

## How it's built

| Crate | |
|---|---|
| `core` | The document: text in a rope, cursors, undo and auto indent |
| `app` | Windows, tabs, settings, the Problems tab and saving |
| `lsp` | Talks to language servers |
| `runner` | Runs tests, and explains failures |
| `sync` | Merges settings between computers |
| `syntax` | Colours and symbols, with Tree-sitter |

A few rules hold it together:

- **Typing never waits.** Saving, colouring, searching and language servers work on a snapshot in the background. Results carry a version, so an answer about old text is never applied to new text.
- **Saving is all or nothing.** A new file is written next to the old one and swapped in. If another program changed the file in the meantime, nothing is overwritten.
- **Sync merges setting by setting.** Each has its own time of change, and the latest wins.

## Tests

```sh
cargo test --release --workspace
```

Every practice problem is checked too. In both languages, correct answers have to pass and an empty one has to fail. So do typical wrong ones: hundreds in Python, and a few in C++ for mistakes that only show there. `python3 crates/app/problems/check.py` also checks that answers which are correct but too slow are turned down.

The tests are defined once. `crates/app/problems/build.py` writes them out for both languages, and adds random ones whose results come from the reference answer. **The solutions are in `crates/app/problems`, so don't look there if you want to solve them yourself.**

## Credits

- [Grind 75](https://www.techinterviewhandbook.org/grind75) is by Yangshun Tay, and Top Interview 150 is a list by [LeetCode](https://leetcode.com). Preon takes the choice of problems from them. The descriptions, tests and solutions here were written for Preon, and each problem links to the original.
- Preon isn't affiliated with or endorsed by LeetCode.
- It was built with AI: designed and directed by me, with most of the code written by Claude.

## Licence

[MIT](LICENSE)
