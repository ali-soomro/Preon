# Longest Palindrome
#
# Use as many of the letters as you can to build a text that reads the same in both
# directions. Return its length. Capital and small letters are different.
#
# "abccccdd" -> 7, for example "dccaccd"
#
# https://leetcode.com/problems/longest-palindrome
# Press Cmd+B to run the tests, which are in tests/test_longest_palindrome.py.


def longest(letters):
    odd = sum(letters.count(c) % 2 for c in set(letters))
    return len(letters) - max(0, odd - 1)
