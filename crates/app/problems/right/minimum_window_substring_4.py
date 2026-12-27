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
    need = Counter(letters); left = 0; best = ""; missing = len(letters)
    for r, c in enumerate(text):
        missing -= need[c] > 0; need[c] -= 1
        while not missing:
            if not best or r - left < len(best): best = text[left:r + 1]
            need[text[left]] += 1; missing += need[text[left]] > 0; left += 1
    return best
