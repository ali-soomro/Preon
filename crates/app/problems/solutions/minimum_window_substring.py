# Minimum Window Substring
#
# Find the shortest unbroken piece of the text that contains all the letters. If a
# letter is asked for twice, it must be there twice. Return that piece, or "" if there
# isn't one. There's never a tie. It must be quick for long texts too.
#
# "ADOBECODEBANC" and "ABC" -> "BANC"
#
# https://leetcode.com/problems/minimum-window-substring
# Press Cmd+B to run the tests, which are in tests/test_minimum_window_substring.py.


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
