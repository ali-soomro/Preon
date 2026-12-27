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
    if Counter(letters) - Counter(text): return ""
    need = set(letters); have = Counter(); left = 0; best = ""
    for r, c in enumerate(text):
        have[c] += 1
        while all(have[k] for k in need):
            if not best or r - left + 1 < len(best): best = text[left:r + 1]
            have[text[left]] -= 1; left += 1
    return best
