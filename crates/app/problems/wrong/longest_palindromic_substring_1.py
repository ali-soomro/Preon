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
    other = text[::-1]
    best, end = 0, 0
    before = [0] * (len(text) + 1)
    for i in range(1, len(text) + 1):
        now = [0] * (len(text) + 1)
        for j in range(1, len(text) + 1):
            if text[i - 1] == other[j - 1]:
                now[j] = before[j - 1] + 1
                if now[j] > best:
                    best, end = now[j], i
        before = now
    return text[end - best:end]
