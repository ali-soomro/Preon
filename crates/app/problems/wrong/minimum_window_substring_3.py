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
    from collections import Counter
    need = Counter(letters); have = Counter(); left = 0; best = ""; done = 0
    for r, c in enumerate(text):
        have[c] += 1
        if have[c] == need[c]: done += 1
        while done == len(need):
            if not best or r - left + 1 <= len(best): best = text[left:r + 1]
            d = text[left]; have[d] -= 1; left += 1
            if d in need and have[d] == 0: done -= 1
    return best
