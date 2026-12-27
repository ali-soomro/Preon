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
    need, best = Counter(letters), ""
    for i in range(len(text)):
        have = Counter()
        for j in range(i, len(text)):
            have[text[j]] += 1
            if all(have[c] >= n for c, n in need.items()):
                if not best or j - i + 1 < len(best): best = text[i:j + 1]
                break
    return best
