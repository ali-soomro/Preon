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
    for size in range(n, 0, -1):
        for i in range(n - size + 1):
            piece = text[i:i + size]
            if piece == piece[::-1]:
                return piece
