# Longest Substring Without Repeating Characters
#
# Return the length of the longest piece of the text in which no character appears
# twice. The piece must be unbroken. It must be quick for long texts too.
#
# "abcabcbb" -> 3, from "abc"
#
# https://leetcode.com/problems/longest-substring-without-repeating-characters
# Press Cmd+B to run the tests.


def longest(text):
    seen, start, best = set(), 0, 0
    for i, c in enumerate(text):
        while c in seen:
            seen.remove(text[start])
            start += 1
        seen.add(c)
        best = max(best, i - start + 1)
    return best


# ---- Tests ----


def test_example():
    assert longest("abcabcbb") == 3


def test_all_the_same():
    assert longest("bbbbb") == 1


def test_must_be_unbroken():
    assert longest("pwwkew") == 3


def test_empty():
    assert longest("") == 0


def test_repeat_far_back():
    assert longest("abba") == 2


def test_spaces_and_symbols():
    assert longest("a b!a") == 4


def test_long_text():
    text = "".join(chr(200 + i) for i in range(7_000)) * 8
    assert longest(text) == 7_000


def test_part_can_stay():
    assert longest("dvdf") == 3
