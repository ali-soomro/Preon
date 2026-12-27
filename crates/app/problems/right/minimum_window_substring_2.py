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
    need = {c: letters.count(c) for c in letters}
    best = ""
    left = 0
    from collections import Counter
    have = Counter()
    for r, c in enumerate(text):
        have[c] += 1
        while have[text[left]] > need.get(text[left], 0):
            have[text[left]] -= 1; left += 1
            if left > r: break
        if left <= r and all(have[k] >= need[k] for k in need):
            if not best or r - left + 1 < len(best): best = text[left:r + 1]
    return best
