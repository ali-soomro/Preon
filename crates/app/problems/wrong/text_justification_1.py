# Text Justification
#
# Lay out the words in lines of exactly the given width. Put as many words as fit on
# each line, with at least one space between them. Then spread out the spaces so that
# the line is full. If they don't divide evenly, the gaps on the left get one more.
#
# The last line, and any line with only one word, isn't spread out: use single spaces,
# and fill the end with spaces. Return the lines.
#
# https://leetcode.com/problems/text-justification
# Press Cmd+B to run the tests.


def justify(words, width):
    lines, line = [], []
    for word in words:
        if sum(map(len, line)) + len(line) + len(word) > width:
            room, gaps = width - sum(map(len, line)), len(line) - 1
            if gaps: lines.append("".join(w + " " * (room // gaps + (gaps - 1 - i < room % gaps)) for i, w in enumerate(line[:-1])) + line[-1])
            else: lines.append(line[0].ljust(width))
            line = []
        line.append(word)
    return lines + [" ".join(line).ljust(width)]


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(justify(["This", "is", "an", "example", "of", "text", "justification."], 16)) == ["This    is    an", "example  of text", "justification.  "]


def test_one_word_on_a_line():
    assert plain(justify(["What", "must", "be", "acknowledgment", "shall", "be"], 16)) == ["What   must   be", "acknowledgment  ", "shall be        "]


def test_one_word():
    assert plain(justify(["a"], 3)) == ["a  "]


def test_fits_exactly():
    assert plain(justify(["ab", "cd"], 5)) == ["ab cd"]


def test_extra_space_goes_left():
    assert plain(justify(["a", "b", "c", "d"], 6)) == ["a  b c", "d     "]


def test_each_word_fills_a_line():
    assert plain(justify(["abc", "def"], 3)) == ["abc", "def"]


def test_two_extra_spaces():
    assert plain(justify(["a", "b", "c", "d", "efghij"], 9)) == ["a  b  c d", "efghij   "]
