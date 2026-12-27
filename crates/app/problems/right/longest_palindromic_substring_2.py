# Longest Palindromic Substring
#
# Find the longest unbroken piece of the text that reads the same in both directions.
# If several are equally long, any of them is fine.
#
# "babad" -> "bab" or "aba"
#
# https://leetcode.com/problems/longest-palindromic-substring
# Press Cmd+B to run the tests, which are in tests/test_longest_palindromic_substring.py.


def longest_palindrome(text):
    n = len(text)
    ok = [[False] * n for _ in range(n)]
    best = text[0]
    for l in range(n - 1, -1, -1):
        for r in range(l, n):
            if text[l] == text[r] and (r - l < 3 or ok[l + 1][r - 1]):
                ok[l][r] = True
                if r - l + 1 > len(best):
                    best = text[l:r + 1]
    return best
