# Is Subsequence
#
# Return True if you can get part by removing some letters from the text, or none,
# without changing the order of the rest.
#
# "ace" is in "abcde" in this way, but "aec" isn't
#
# https://leetcode.com/problems/is-subsequence
# Press Cmd+B to run the tests, which are in tests/test_is_subsequence.py.


def is_subsequence(part, text):
    letters = iter(text)
    return all(c in letters for c in part)
