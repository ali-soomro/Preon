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
        for l, r in ((i, i), (i, i + 1)):
            while l >= 0 and r < len(text) and text[l] == text[r]:
                l -= 1
                r += 1
            if r - l - 1 > len(best):
                best = text[l + 1:r]
    return best
