# Minimum Window Substring
#
# Find the shortest unbroken piece of the text that contains all the letters. If a
# letter is asked for twice, it must be there twice. Return that piece, or "" if there
# isn't one. There's never a tie. It must be quick for long texts too.
#
# "ADOBECODEBANC" and "ABC" -> "BANC"
#
# https://leetcode.com/problems/minimum-window-substring
# Press Cmd+B to run the tests.


def smallest_window(text, letters):
    need = {}
    for c in letters: need[c] = need.get(c, 0) + 1
    missing, start, best = len(letters), 0, ""
    for end, c in enumerate(text):
        if need.get(c, 0) > 0: missing -= 1
        need[c] = need.get(c, 0) - 1
        while not missing:
            if not best or end - start + 1 < len(best): best = text[start:end + 1]
            need[text[start]] += 1
            if need[text[start]] > 0: missing += 1
            start += 1
    return best


# ---- Tests ----


def test_example():
    assert smallest_window("ADOBECODEBANC", "ABC") == "BANC"


def test_all_of_it():
    assert smallest_window("a", "a") == "a"


def test_not_enough():
    assert smallest_window("a", "aa") == ""


def test_twice():
    assert smallest_window("abcdba", "aab") == "abcdba"


def test_at_the_start():
    assert smallest_window("cabxxxxabyyc", "abc") == "cab"


def test_long_text():
    assert smallest_window("a" * 40_000 + "b" + "c" * 40_000, "abc") == "abc"
