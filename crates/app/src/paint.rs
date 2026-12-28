//! Draws the window. Only the visible lines are read and laid out, whatever the file's size.

use crate::{
    keymap::{self, Command, QuitEditor, Run},
    look::look,
    workspace::{Page, Workspace},
};
use editor_core::Document;
use editor_lsp::Severity;
use editor_syntax::Style;
use gpui::{
    App, Bounds, Context, ElementInputHandler, Entity, Font, MouseButton, MouseDownEvent,
    MouseMoveEvent, Pixels, Point, ScrollDelta, ScrollEvent, ShapedLine, TextAlign, TextRun,
    UnderlineStyle, Window, canvas, div, fill, point, prelude::*, px, rgb, size,
};
use std::ops::Range;

/// Longer lines are drawn a piece at a time.
const LONG_LINE_BYTES: usize = 10_000;
/// Pieces start at multiples of this many characters, and are three times as long.
const PIECE: usize = 3_000;
const POPUP_ROWS: usize = 10;

/// For everything that isn't code. It's the system's own font.
const FONT: &str = ".SystemUIFont";

pub(crate) fn button(label: impl Into<gpui::SharedString>, on: bool) -> gpui::Div {
    let theme = &look().theme;
    div()
        .px(px(10.))
        .py(px(3.))
        .flex_none()
        .rounded(px(5.))
        .cursor_pointer()
        .text_color(rgb(theme.text))
        .bg(rgb(if on { theme.selected } else { theme.panel }))
        .hover(|it| it.bg(rgb(theme.selected)))
        .child(label.into())
}

/// A quieter button, for what you rarely need.
pub(crate) fn link(label: &'static str) -> gpui::Div {
    let theme = &look().theme;
    div()
        .px(px(8.))
        .py(px(3.))
        .flex_none()
        .rounded(px(5.))
        .cursor_pointer()
        .text_color(rgb(theme.text))
        .hover(|it| it.bg(rgb(theme.background)))
        .child(label)
}

/// A row of choices, one of which is on.
pub(crate) fn segments() -> gpui::Div {
    div().flex().flex_none().gap(px(2.)).p(px(2.)).rounded(px(7.)).bg(rgb(look().theme.panel))
}

pub(crate) fn segment(label: String, on: bool) -> gpui::Div {
    let theme = &look().theme;
    div()
        .px(px(12.))
        .py(px(4.))
        .rounded(px(5.))
        .cursor_pointer()
        .map(|it| if on { it.bg(rgb(theme.selected)).text_color(rgb(theme.text)) } else { it.hover(|it| it.text_color(rgb(theme.text))) })
        .child(label)
}

pub(crate) fn heading(text: &'static str) -> gpui::Div {
    div().text_size(px(22.)).font_weight(gpui::FontWeight::SEMIBOLD).text_color(rgb(look().theme.text)).child(text)
}

/// A page such as Problems or Settings, made of columns.
pub(crate) fn page() -> gpui::Div {
    div().flex().flex_col().flex_1().min_h_0()
}

/// Keeps lines short enough to read in a wide window, by leaving room at both sides.
pub(crate) fn column() -> gpui::Div {
    div().flex().flex_col().flex_none().w_full().max_w(px(900.)).mx_auto().px_6()
}

fn color(severity: Severity) -> u32 {
    let theme = &look().theme;
    match severity {
        Severity::Error => theme.failed,
        Severity::Warning => theme.warning,
        Severity::Info => theme.info,
    }
}

/// The part of a line that's drawn: all of it, unless it's very long.
struct Row {
    /// Where the part is in the document.
    range: Range<usize>,
    text: String,
    /// How far from the start of the line it's drawn.
    x: f32,
}

impl Row {
    /// `near` is the character that must be included.
    fn new(document: &Document, line: usize, near: usize, char_width: f32) -> Self {
        let (start, end) = (document.line_start(line), document.line_end(line));
        if end - start <= LONG_LINE_BYTES {
            return Row { range: start..end, text: document.slice(start..end), x: 0. };
        }
        let text = document.snapshot();
        let (first, last) = (text.byte_to_char(start), text.byte_to_char(end));
        // Placed as if every character before it had the same width, which is true for most
        // code. Measuring them all would make each frame slow.
        let skipped = (near.min(last - first) / PIECE).saturating_sub(1) * PIECE;
        let from = first + skipped;
        let range = text.char_to_byte(from)..text.char_to_byte((from + 3 * PIECE).min(last));
        Row { text: document.slice(range.clone()), range, x: skipped as f32 * char_width }
    }

    fn at_scroll(document: &Document, line: usize, scroll: f64, char_width: f32) -> Self {
        Row::new(document, line, (scroll / char_width as f64) as usize, char_width)
    }
}

fn char_width(window: &Window) -> f32 {
    f32::from(shape("0", 0, &[], window).width()).max(1.)
}


fn style_color(style: Style) -> u32 {
    let theme = &look().theme;
    match style {
        Style::Comment => theme.comment,
        Style::Constant => theme.constant,
        Style::Escape => theme.escape,
        Style::Function => theme.function,
        Style::Keyword => theme.keyword,
        Style::Number => theme.number,
        Style::Operator => theme.operator,
        Style::Property => theme.property,
        Style::String => theme.string,
        Style::Type => theme.r#type,
    }
}

/// Tabs are drawn as spaces, so positions in the drawn text differ from the real ones.
struct Tabs {
    at: Vec<usize>,
    length: usize,
}

impl Tabs {
    fn new(text: &str) -> Self {
        Tabs { at: text.match_indices('\t').map(|(i, _)| i).collect(), length: text.len() }
    }
    fn drawn(&self, at: usize) -> usize {
        let at = at.min(self.length);
        at + self.at.partition_point(|tab| *tab < at) * (look().tab.len() - 1)
    }
}

fn undrawn(text: &str, target: usize) -> usize {
    let mut width = 0;
    for (i, c) in text.char_indices() {
        let next = width + if c == '\t' { look().tab.len() } else { c.len_utf8() };
        // Clicking in the second half of a tab lands after it.
        if next > target {
            return if c == '\t' && target - width >= look().tab.len() / 2 { i + 1 } else { i };
        }
        width = next;
    }
    text.len()
}

fn shape(text: &str, color: u32, marks: &[(Range<usize>, Severity)], window: &Window) -> ShapedLine {
    shape_styled(text, color, &[], marks, window)
}

/// `styles` must be in order and not overlap. All ranges are in drawn positions.
fn shape_styled(
    text: &str,
    color: u32,
    styles: &[(Range<usize>, Style)],
    marks: &[(Range<usize>, Severity)],
    window: &Window,
) -> ShapedLine {
    let shown = text.replace('\t', &look().tab);
    let font = Font { family: look().font.clone(), ..window.text_style().font() };
    let mut edges = vec![0, shown.len()];
    edges.extend(marks.iter().flat_map(|(range, _)| [range.start, range.end]));
    edges.extend(styles.iter().flat_map(|(range, _)| [range.start, range.end]));
    edges.sort();
    edges.dedup();
    let mut styles = styles.iter().peekable();
    let runs: Vec<TextRun> = edges
        .windows(2)
        .map(|pair| {
            let covering = marks.iter().filter(|(range, _)| range.start <= pair[0] && pair[1] <= range.end);
            while styles.next_if(|(range, _)| range.end <= pair[0]).is_some() {}
            let style = styles.peek().filter(|(range, _)| range.start <= pair[0]).map(|(_, style)| *style);
            TextRun {
                len: pair[1] - pair[0],
                font: font.clone(),
                color: rgb(style.map_or(color, style_color)).into(),
                background_color: None,
                underline: covering.map(|(_, severity)| *severity).min().map(|severity| UnderlineStyle {
                    thickness: px(1.),
                    color: Some(rgb(self::color(severity)).into()),
                    wavy: true,
                }),
                strikethrough: None,
            }
        })
        .collect();
    window.text_system().shape_line(shown.into(), px(look().font_size), &runs, None)
}

/// A one-line text box, with its selection or cursor.
pub(crate) fn render_box(text: &Document, active: bool, this: &Entity<Workspace>) -> gpui::Div {
    let selection = text.selections()[0];
    let range = selection.range();
    let part = |range: Range<usize>| div().flex_none().whitespace_nowrap().child(text.slice(range).replace('\t', &look().tab));
    let cursor = || {
        let this = this.clone();
        // Remembers where it is, so the system can show its input menus there.
        let place = canvas(|_, _, _| (), move |bounds, _, _, cx| this.update(cx, |this, _| this.box_caret = bounds.origin));
        div().flex_none().w(px(2.)).h(px(16.)).when(active, |it| it.bg(rgb(look().theme.accent)).child(place.size_full()))
    };
    let start_first = selection.head < selection.anchor;
    div()
        .flex()
        .items_center()
        .h(px(22.))
        .px_1()
        .bg(rgb(look().theme.background))
        .text_color(rgb(look().theme.text))
        // Keep the end of a long text in view, because that's where you type.
        .when(range.end == text.len() && text.len() > 60, |it| it.justify_end().overflow_hidden())
        .child(part(0..range.start))
        .when(start_first, |it| it.child(cursor()))
        .child(part(range.clone()).when(active, |it| it.bg(rgb(look().theme.selected))))
        .when(!start_first, |it| it.child(cursor()))
        .child(part(range.end..text.len()))
}

/// A text box to search with. It says what for while it's empty.
pub(crate) fn search_box(text: &Document, hint: &'static str, active: bool, this: &Entity<Workspace>) -> gpui::Div {
    let theme = &look().theme;
    div()
        .flex()
        .flex_1()
        .min_w_0()
        .items_center()
        .h(px(30.))
        .px_2()
        .rounded(px(7.))
        .border_1()
        .border_color(rgb(theme.selected))
        .bg(rgb(theme.panel))
        .child(render_box(text, active, this).min_w_0().overflow_hidden().bg(rgb(theme.panel)))
        .when(text.is_empty(), |it| it.child(div().whitespace_nowrap().child(hint)))
}

impl Workspace {
    fn offset_at(&self, position: Point<Pixels>, window: &Window) -> usize {
        let (tab, bounds) = (self.tab(), self.bounds);
        let y = f32::from(position.y - bounds.top()) as f64 + tab.scroll.1;
        let line = ((y / look().line_height as f64).max(0.) as usize).min(tab.document.line_count() - 1);
        let row = Row::at_scroll(&tab.document, line, tab.scroll.0, char_width(window));
        let x = position.x - bounds.left() - px(look().gutter) + px(tab.scroll.0 as f32 - row.x);
        let column = undrawn(&row.text, shape(&row.text, 0, &[], window).closest_index_for_x(x));
        row.range.start + column
    }

    fn scroll_by(&mut self, x: f64, y: f64, window: &Window) {
        if x != 0. {
            // To the end of the longest line and a little further, as when the cursor is there.
            let end = self.widest() as f64 * char_width(window) as f64 + 60.;
            let most = (end - (f32::from(self.bounds.size.width) - look().gutter) as f64).max(0.);
            let scroll = &mut self.tab_mut().scroll;
            scroll.0 = (scroll.0 - x).min(most);
        }
        self.tab_mut().scroll.1 -= y;
        self.clamp_scroll();
    }

    /// At most how many columns the longest line has. Wide characters have more bytes than columns.
    fn widest(&mut self) -> usize {
        let tab = self.tab();
        let (id, version) = (tab.id, tab.document.version());
        if let Some((for_id, for_version, widest)) = self.widest
            && (for_id, for_version) == (id, version)
        {
            return widest;
        }
        let (mut widest, mut columns) = (0, 0);
        for chunk in tab.document.snapshot().chunks() {
            for byte in chunk.bytes() {
                columns = match byte {
                    b'\n' => 0,
                    b'\t' => columns + look().tab.len(),
                    _ => columns + 1,
                };
                widest = widest.max(columns);
            }
        }
        self.widest = Some((id, version, widest));
        widest
    }

    fn clamp_scroll(&mut self) {
        let tab = self.tab_mut();
        let most = (tab.document.line_count() - 1) as f64 * look().line_height as f64;
        tab.scroll = (tab.scroll.0.max(0.), tab.scroll.1.clamp(0., most));
    }

    fn scroll_to_cursor(&mut self, bounds: Bounds<Pixels>, window: &Window) {
        let tab = self.tab_mut();
        if !std::mem::take(&mut tab.reveal) {
            return;
        }
        let document = &tab.document;
        let head = document.newest();
        let line = document.line_of(head);
        let (height, row) = (f32::from(bounds.size.height) as f64, look().line_height as f64);
        let top = line as f64 * row;
        if top < tab.scroll.1 || top + row > tab.scroll.1 + height {
            let far = top + height < tab.scroll.1 || top > tab.scroll.1 + 2. * height;
            tab.scroll.1 = if far { top - height / 3. } else if top < tab.scroll.1 { top } else { top + row - height };
        }
        let text = document.snapshot();
        let near = text.byte_to_char(head) - text.byte_to_char(document.line_start(line));
        let part = Row::new(document, line, near, char_width(window));
        let column = Tabs::new(&part.text).drawn(head - part.range.start);
        let x = (part.x + f32::from(shape(&part.text, 0, &[], window).x_for_index(column))) as f64;
        let width = (f32::from(bounds.size.width) - look().gutter) as f64;
        if x < tab.scroll.0 {
            tab.scroll.0 = (x - 40.).max(0.);
        } else if x > tab.scroll.0 + width - 20. {
            tab.scroll.0 = x - width + 60.;
        }
        self.clamp_scroll();
    }

    fn paint(this: &Entity<Self>, bounds: Bounds<Pixels>, window: &mut Window, cx: &mut App) {
        this.update(cx, |this, _| {
            // When the tests or the find box take up room, the line you're on mustn't end up behind them.
            let (before, row) = (f32::from(this.bounds.size.height) as f64, look().line_height as f64);
            if bounds.size.height < this.bounds.size.height {
                let tab = this.tab_mut();
                let top = tab.document.line_of(tab.document.newest()) as f64 * row - tab.scroll.1;
                tab.reveal |= top + row > 0. && top < before;
            }
            this.bounds = bounds;
            this.clamp_scroll();
            this.scroll_to_cursor(bounds, window);
        });
        let workspace = this.read(cx);
        let (tab, focus) = (workspace.tab(), workspace.focus.clone());
        let (document, row) = (&tab.document, look().line_height as f64);
        let first = (tab.scroll.1 / row) as usize;
        let last = ((tab.scroll.1 + f32::from(bounds.size.height) as f64) / row).ceil() as usize;
        let left = bounds.left() + px(look().gutter) - px(tab.scroll.0 as f32);

        let (mut quads, mut lines, mut numbers) = (vec![], vec![], vec![]);
        let mut caret = None;
        // No line number or cursor when no file is open.
        let last = if workspace.nothing_open() { first } else { last.min(document.line_count()) };
        let char_width = char_width(window);
        let visible = if first < last { document.line_start(first)..document.line_end(last - 1) } else { 0..0 };
        let tree = tab.colours.as_ref().and_then(|colours| Some((colours.grammar, colours.tree.as_ref()?)));
        let styles = match tree {
            // Very long lines would take too long to colour on every frame.
            Some((grammar, tree)) if visible.len() < 200_000 => grammar.styles(tree, &document.snapshot(), visible.clone()),
            _ => vec![],
        };
        let matches = &workspace.find.matches.ranges;
        let matches = if workspace.find.open && workspace.matches_are_current() {
            let from = matches.partition_point(|range| range.end <= visible.start);
            &matches[from..matches.partition_point(|range| range.start < visible.end).max(from)]
        } else {
            &[]
        };
        // There can be a great many cursors, so look only at the ones in view.
        let from = document.selections().partition_point(|s| s.range().end < visible.start);
        let to = document.selections().partition_point(|s| s.range().start <= visible.end).max(from);
        let selections = &document.selections()[from..to];
        for line in first..last {
            let y = bounds.top() + px((line as f64 * row - tab.scroll.1) as f32);
            let line_end = document.line_end(line);
            let Row { range: Range { start, end }, text, x: part_x } = Row::at_scroll(document, line, tab.scroll.0, char_width);
            let left = left + px(part_x);
            let tabs = Tabs::new(&text);
            let marks: Vec<_> = document
                .marks()
                .iter()
                .zip(&tab.problems)
                .filter(|(mark, _)| mark.start <= end && mark.end >= start)
                .map(|(mark, problem)| {
                    let from = tabs.drawn(mark.start.saturating_sub(start));
                    (from..tabs.drawn(mark.end - start).max(from), problem.0)
                })
                .collect();
            let near = styles.partition_point(|(range, _)| range.end <= start);
            let line_styles: Vec<_> = styles[near..]
                .iter()
                .take_while(|(range, _)| range.start < end)
                .map(|(range, style)| {
                    (tabs.drawn(range.start.saturating_sub(start))..tabs.drawn(range.end - start), *style)
                })
                .collect();
            let shaped = shape_styled(&text, look().theme.text, &line_styles, &marks, window);
            let x = |at: usize| left + shaped.x_for_index(tabs.drawn(at - start));
            for found in matches.iter().filter(|range| range.start < end && range.end > start) {
                let (from, to) = (x(found.start.max(start)), x(found.end.min(end)));
                quads.push(fill(Bounds::from_corners(point(from, y), point(to, y + px(look().line_height))), rgb(look().theme.found)));
            }
            for (i, selection) in selections.iter().enumerate() {
                let range = selection.range();
                if !selection.is_empty() && range.start <= end && range.end > start {
                    // A selected line ending shows as a little extra width.
                    let to = if range.end > line_end { x(end) + px(6.) } else { x(range.end.min(end)) };
                    let from = x(range.start.max(start));
                    quads.push(fill(Bounds::from_corners(point(from, y), point(to, y + px(look().line_height))), rgb(look().theme.selected)));
                }
                if (start..=end).contains(&selection.head) {
                    let origin = point(x(selection.head), y);
                    lines.push((None, Some(fill(Bounds::new(origin, size(px(2.), px(look().line_height))), rgb(look().theme.accent)))));
                    if from + i == 0 {
                        caret = Some(origin);
                    }
                }
            }
            let worst = marks.iter().map(|(_, severity)| *severity).min();
            let number = shape(&(line + 1).to_string(), worst.map_or(look().theme.dim, color), &[], window);
            numbers.push((point(bounds.left() + px(look().gutter - 18.) - number.width(), y), number));
            lines.push((Some((point(left, y), shaped)), None));
        }

        window.handle_input(&focus, ElementInputHandler::new(bounds, this.clone()), cx);
        let text_area = Bounds::from_corners(point(bounds.left() + px(look().gutter - 2.), bounds.top()), bounds.bottom_right());
        window.with_content_mask(Some(gpui::ContentMask { bounds: text_area }), |window| {
            for quad in quads {
                window.paint_quad(quad);
            }
            for (text, cursor) in lines {
                if let Some((origin, line)) = text {
                    line.paint(origin, px(look().line_height), TextAlign::Left, None, window, cx).ok();
                }
                if let Some(cursor) = cursor {
                    window.paint_quad(cursor);
                }
            }
        });
        for (origin, number) in numbers {
            number.paint(origin, px(look().line_height), TextAlign::Left, None, window, cx).ok();
        }
        let moved = caret.filter(|caret| *caret != this.read(cx).caret);
        if let Some(caret) = moved {
            this.update(cx, |this, cx| {
                this.caret = caret;
                // Popups are placed before the text is drawn, so they need another frame.
                if this.popup.is_some() || this.hover.is_some() || this.rename.is_some() {
                    cx.notify();
                }
            });
        }
    }

    fn render_popup(&self, cx: &mut Context<Self>) -> Option<gpui::Div> {
        let list = if let Some((name, _)) = &self.rename {
            div().flex().gap_2().px_2().child("Rename to").child(render_box(name, true, &cx.entity()))
        } else if let Some(popup) = &self.popup {
            let first = popup.selected.saturating_sub(POPUP_ROWS - 1);
            let rows = (first..popup.shown.len().min(first + POPUP_ROWS)).map(|row| {
                let offer = popup.item(row).clone();
                let detail: String = offer.item.detail.chars().take(50).collect();
                let label: String = offer.item.label.chars().take(70).collect();
                div()
                    .flex()
                    .gap_4()
                    .justify_between()
                    .px_2()
                    .when(row == popup.selected, |row| row.bg(rgb(look().theme.selected)))
                    .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, _, cx| {
                        cx.stop_propagation();
                        this.take_completion(&offer);
                        cx.notify();
                    }))
                    .child(label)
                    .child(div().text_color(rgb(look().theme.dim)).child(detail))
            });
            div().children(rows)
        } else {
            let hover = self.hover.as_ref()?;
            div().children(hover.lines().take(20).map(|line| div().child(line.chars().take(110).collect::<String>())))
        };
        let caret = self.caret - self.bounds.origin;
        let space = div()
            .absolute()
            .left(caret.x.min(self.bounds.size.width - px(420.)).max(px(0.)))
            .bg(rgb(look().theme.panel))
            .border_1()
            .border_color(rgb(look().theme.selected))
            .p_1()
            .rounded(px(6.))
            .min_w(px(220.))
            .font_family(look().font.clone())
            .text_size(px(12.))
            // Or the click would go to the text behind it and close the box.
            .when(self.rename.is_some() || self.popup.is_some(), |it| it.on_mouse_down(MouseButton::Left, |_, _, cx| cx.stop_propagation()))
            .child(list);
        // Above the line if there isn't room below it.
        let below = caret.y + px(look().line_height);
        Some(if below + px(230.) > self.bounds.size.height && caret.y > px(230.) {
            space.bottom(self.bounds.size.height - caret.y)
        } else {
            space.top(below)
        })
    }

    fn render_find(&self, cx: &mut Context<Self>) -> Option<gpui::Div> {
        let find = &self.find;
        if !find.open {
            return None;
        }
        let button = |label: &'static str, on: bool| button(label, on).when(!on, |it| it.bg(rgb(look().theme.background)));
        let field = |index: usize, cx: &mut Context<Self>| {
            render_box(&find.boxes[index], find.focus == Some(index) && self.rename.is_none(), &cx.entity())
                .flex_1()
                .min_w_0()
                .overflow_hidden()
                .rounded(px(4.))
                .font_family(look().font.clone())
                .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                    window.focus(&this.focus, cx);
                    this.focus_find(index);
                    cx.notify();
                }))
        };
        let toggle = |label, on, command, cx: &mut Context<Self>| {
            button(label, on).on_mouse_down(MouseButton::Left, cx.listener(move |this, _, _, cx| {
                this.toggle(command);
                cx.notify();
            }))
        };
        let replace = |label, all: bool, cx: &mut Context<Self>| {
            button(label, false).on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| this.replace(all, window, cx)))
        };
        let row = || div().flex().gap_2().items_center();
        let label = |text: &'static str| div().w(px(60.)).child(text);
        let problem = find.error.is_some();
        Some(
            div()
                .flex()
                .flex_col()
                .gap_1()
                .px_4()
                .py_2()
                .bg(rgb(look().theme.panel))
                .child(
                    row()
                        .child(label("Find"))
                        .child(field(0, cx))
                        .child(toggle("Aa", find.options.case, Command::ToggleCase, cx))
                        .child(toggle("Word", find.options.word, Command::ToggleWord, cx))
                        .child(toggle(".*", find.options.regex, Command::ToggleRegex, cx))
                        .child(
                            div()
                                .w(px(200.))
                                .overflow_hidden()
                                .whitespace_nowrap()
                                .when(problem, |it| it.text_color(rgb(color(Severity::Error))))
                                .child(self.find_summary()),
                        ),
                )
                .when(find.replacing, |bar| {
                    bar.child(
                        row()
                            .child(label("Replace"))
                            .child(field(1, cx))
                            .child(replace("Replace", false, cx))
                            .child(replace("Replace all", true, cx)),
                    )
                }),
        )
    }

    /// What to do next, when no files are open.
    fn render_start(&self, window: &Window, cx: &mut Context<Self>) -> Option<gpui::Div> {
        if !self.nothing_open() || self.is_starting() || self.goto.is_some() {
            return None;
        }
        let choices = [
            ("Practice problems", Command::Problems),
            ("Go to file", Command::Goto),
            ("Open file", Command::Open),
            ("Open folder", Command::OpenFolder),
            ("New file", Command::New),
        ];
        let rows = choices.map(|(label, command)| {
            let keys = window.highest_precedence_binding_for_action(&Run(command)).map(|binding| {
                let keys: Vec<String> = binding.keystrokes().iter().map(|key| key.inner().unparse(gpui::OperatingSystem::Mac)).collect();
                keymap::pretty(&keys.join(" "))
            });
            div()
                .flex()
                .justify_between()
                .px_3()
                .py(px(6.))
                .rounded(px(4.))
                .cursor_pointer()
                .hover(|row| row.bg(rgb(look().theme.panel)))
                .child(div().text_color(rgb(look().theme.text)).child(label))
                .children(keys)
                .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, window, cx| {
                    cx.stop_propagation();
                    window.focus(&this.focus, cx);
                    this.run(&Run(command), window, cx);
                    cx.notify();
                }))
        });
        let list = div().w(px(280.)).flex().flex_col().children(rows);
        Some(div().absolute().top_0().left_0().size_full().flex().items_center().justify_center().child(list))
    }

    fn render_tabs(&self, window: &Window, cx: &mut Context<Self>) -> gpui::Div {
        let page = |label: &'static str, page: Page, cx: &mut Context<Self>| {
            div()
                .flex_none()
                .px_4()
                .py_2()
                .when(self.front == Some(page), |tab| tab.bg(rgb(look().theme.background)).text_color(rgb(look().theme.text)))
                .child(label)
                .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, _, cx| {
                    match page {
                        Page::Settings => this.open_settings(cx),
                        Page::Shortcuts => this.open_shortcuts(),
                        Page::Problems => this.open_problems(),
                    }
                    cx.notify();
                }))
        };
        let shortcuts = self.shortcuts.is_some().then(|| page("Keyboard Shortcuts", Page::Shortcuts, cx));
        let settings = self.settings.is_some().then(|| page("Settings", Page::Settings, cx));
        let problems = self.problems_screen.is_some().then(|| page("Problems", Page::Problems, cx));
        let tabs = if self.nothing_open() { &[] } else { &self.tabs[..] };
        let (strip, shown) = &self.tab_strip;
        // Its own width and the room for it can change too.
        let pages = [self.shortcuts.is_some(), self.settings.is_some(), self.problems_screen.is_some()].iter().filter(|open| **open).count();
        let now = (self.tab().id, self.active, self.tab().name().len() * 8 + self.tab().is_unsaved() as usize * 4 + pages, f32::from(window.viewport_size().width));
        if shown.replace(now) != now {
            strip.scroll_to_item(self.active);
        }
        // They scroll if there isn't enough room, and the one you're in stays in view.
        let files = div().id("tabs").flex().min_w_0().overflow_x_scroll().track_scroll(strip).children(tabs.iter().enumerate().map(|(index, tab)| {
            let dot = if tab.is_unsaved() { " ●" } else { "" };
            div()
                .flex_none()
                .whitespace_nowrap()
                .px_4()
                .py_2()
                .when(index == self.active && self.front.is_none(), |tab| tab.bg(rgb(look().theme.background)).text_color(rgb(look().theme.text)))
                .child(format!("{}{dot}", tab.name()))
                .on_mouse_down(MouseButton::Left, cx.listener(move |this, _, _, cx| {
                    if index < this.tabs.len() {
                        this.activate(index, cx);
                    }
                }))
        }));
        let mac = cfg!(target_os = "macos");
        // The rest of the row moves the window, like any title bar.
        let space = div().flex_1().min_w(px(40.)).h(px(36.)).when(mac, |it| {
            it.on_mouse_down(MouseButton::Left, |event: &MouseDownEvent, window, _| {
                if event.click_count == 2 { window.titlebar_double_click() } else { window.start_window_move() }
            })
        });
        let bar = div().flex().flex_none().bg(rgb(look().theme.panel)).items_center();
        // Room for the close, minimise and zoom buttons. Full screen has none.
        let bar = bar.when(mac && !window.is_fullscreen(), |it| it.pl(px(84.)));
        bar.children(problems).child(files).children(shortcuts).children(settings).child(space).children(self.problems_screen.is_none().then(|| {
            div().flex_none().px_4().py_2().child("Problems").on_mouse_down(MouseButton::Left, cx.listener(|this, _, _, cx| {
                this.open_problems();
                cx.notify();
            }))
        })).child(
            div().flex_none().px_4().py_2().child("⚙ Settings").on_mouse_down(MouseButton::Left, cx.listener(|this, _, _, cx| {
                this.open_settings(cx);
                cx.notify();
            })),
        )
    }

    fn render_status(&self) -> gpui::Div {
        let position = self.cursor();
        let message = self.message();
        let (problem, tint) = match self.problem_here() {
            _ if !message.is_empty() => (message, look().theme.text),
            Some((severity, message)) => (message.lines().next().unwrap_or("").to_string(), color(*severity)),
            None => (String::new(), look().theme.text),
        };
        let count = |wanted| self.tab().problems.iter().filter(|(severity, _)| *severity == wanted).count();
        let cursors = self.tab().document.selections().len();
        // These describe a file, so they're left out when there isn't one on screen.
        let empty = self.nothing_open() || self.front.is_some();
        let mut right = if empty { String::new() } else { format!("{} errors  {} warnings   ", count(Severity::Error), count(Severity::Warning)) };
        if let Some(sync) = self.sync_status() {
            right = format!("{sync}   {right}");
        }
        if cursors > 1 {
            right += &format!("{cursors} cursors   ");
        }
        if !empty {
            right += &format!("Line {}, Column {}", position.line + 1, position.utf16 + 1);
        }
        div()
            .flex()
            .justify_between()
            .gap_4()
            .px_4()
            .py_1()
            .text_size(px(12.))
            .bg(rgb(look().theme.panel))
            // Stays until it's solved, unlike messages.
            .children(self.session_problem.then(|| {
                div().flex_none().text_color(rgb(look().theme.failed)).child("Save your files: unsaved text isn't being kept")
            }))
            .child(div().flex_1().min_w_0().overflow_hidden().whitespace_nowrap().text_color(rgb(tint)).child(problem))
            .child(right)
    }
}

impl Render for Workspace {
    fn render(&mut self, window: &mut Window, cx: &mut Context<Self>) -> impl IntoElement {
        window.set_window_title(&match self.front {
            Some(Page::Shortcuts) => "Keyboard Shortcuts".into(),
            Some(Page::Settings) => "Settings".into(),
            Some(Page::Problems) => "Problems".into(),
            None if self.nothing_open() => "Preon".into(),
            None => self.tab().name(),
        });
        window.set_window_edited(self.tabs.iter().any(|tab| tab.is_unsaved()));
        self.update_background(cx);
        if let gpui::WindowBounds::Windowed(bounds) = window.window_bounds() {
            self.window_bounds = Some([bounds.origin.x, bounds.origin.y, bounds.size.width, bounds.size.height].map(f32::from));
        }
        let this = cx.entity();
        let input = this.clone();
        div()
            .size_full()
            .flex()
            .flex_col()
            .bg(rgb(look().theme.background))
            .text_color(rgb(look().theme.dim))
            .font_family(FONT)
            .text_size(px(13.))
            .track_focus(&self.focus)
            .key_context(if self.find.focus.is_some() && self.rename.is_none() && self.goto.is_none() { "Workspace find" } else { "Workspace" })
            .on_action(cx.listener(|this, run: &Run, window, cx| this.run(run, window, cx)))
            .on_action(cx.listener(|this, _: &QuitEditor, window, cx| this.run(&Run(Command::Quit), window, cx)))
            .capture_any_mouse_down(cx.listener(|this, _, _, _| this.acts += 1))
            .child(self.render_tabs(window, cx))
            .children(self.render_shortcuts(window, cx))
            .children(self.render_settings(cx))
            .children(self.render_problems(window, cx))
            .when(self.front.is_some(), |it| {
                // The text itself isn't drawn, but typing must still reach the search box.
                it.child(canvas(|_, _, _| (), move |bounds, _, window, cx| {
                    let focus = input.read(cx).focus.clone();
                    window.handle_input(&focus, ElementInputHandler::new(bounds, input.clone()), cx);
                }).h(px(0.)))
            })
            .when(self.front.is_none(), |it| it.child(
                div()
                    .relative()
                    .flex_1()
                    .min_h_0()
                    .overflow_hidden()
                    .on_mouse_down(MouseButton::Left, cx.listener(|this, event: &MouseDownEvent, window, cx| {
                        window.focus(&this.focus, cx);
                        let at = this.offset_at(event.position, window);
                        let keys = event.modifiers;
                        this.mouse_down(at, event.click_count, keys.alt, keys.shift, cx);
                        if keys.platform {
                            this.go_to_definition(cx);
                        }
                    }))
                    .on_mouse_move(cx.listener(|this, event: &MouseMoveEvent, window, cx| {
                        if event.pressed_button == Some(MouseButton::Left) {
                            let at = this.offset_at(event.position, window);
                            this.mouse_drag(at, cx);
                        }
                    }))
                    .on_mouse_up(MouseButton::Left, cx.listener(|this, _, _, _| this.mouse_up()))
                    .on_mouse_up_out(MouseButton::Left, cx.listener(|this, _, _, _| this.mouse_up()))
                    .on_scroll(cx.listener(|this, event: &ScrollEvent, window, cx| {
                        let (x, y) = match event.delta {
                            ScrollDelta::Pixels(mut delta) => {
                                // Fingers never move perfectly straight.
                                this.gesture.filter(&mut delta, event.touch_phase);
                                (f32::from(delta.x), f32::from(delta.y))
                            }
                            ScrollDelta::Lines(delta) => (delta.x * look().line_height * 3., delta.y * look().line_height * 3.),
                        };
                        this.scroll_by(x as f64, y as f64, window);
                        cx.notify();
                    }))
                    .child(canvas(|_, _, _| (), move |bounds, _, window, cx| Self::paint(&this, bounds, window, cx)).size_full())
                    .children(self.render_start(window, cx))
                    .children(self.render_popup(cx))
                    .children(self.render_goto(cx)),
            ).children(self.render_find(cx)).children(self.render_tests(cx)))
            .child(self.render_status())
    }
}
