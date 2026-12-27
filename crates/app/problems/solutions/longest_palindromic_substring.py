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
    best = ""
    for i in range(len(text)):
        for a, b in ((i, i), (i, i + 1)):
            while a >= 0 and b < len(text) and text[a] == text[b]: a -= 1; b += 1
            if b - a - 1 > len(best): best = text[a + 1:b]
    return best
