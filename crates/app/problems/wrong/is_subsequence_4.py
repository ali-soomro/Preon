# Is Subsequence
#
# Return True if you can get part by removing some letters from the text, or none,
# without changing the order of the rest.
#
# "ace" is in "abcde" in this way, but "aec" isn't
#
# https://leetcode.com/problems/is-subsequence
# Press Cmd+B to run the tests, which are in tests/test_is_subsequence.py.


def is_subsequence(p,t):
    last=-1
    for c in p:
        i=t.find(c)
        if i<=last: return False
        last=i
    return True
