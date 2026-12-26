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
    from collections import Counter
    need, best = Counter(letters), ""
    for i in range(len(text)):
        have = Counter()
        for j in range(i, len(text)):
            have[text[j]] += 1
            if all(have[c] >= n for c, n in need.items()):
                if not best or j - i + 1 < len(best): best = text[i:j + 1]
                break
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
