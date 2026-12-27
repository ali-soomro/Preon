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
    need = Counter(letters); have = Counter(); left = 0; best = ""
    for r, c in enumerate(text):
        have[c] += 1
        while left < r and text[left] not in need:
            left += 1
        while all(have[k] >= need[k] for k in need):
            piece = text[left:r + 1]
            if not best or len(piece) < len(best): best = piece
            have[text[left]] -= 1
            left += 1
    return best
