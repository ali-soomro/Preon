# Longest Palindrome
#
# Use as many of the letters as you can to build a text that reads the same in both
# directions. Return its length. Capital and small letters are different.
#
# "abccccdd" -> 7, for example "dccaccd"
#
# https://leetcode.com/problems/longest-palindrome
# Press Cmd+B to run the tests, which are in tests/test_longest_palindrome.py.


from collections import Counter
def longest(letters):
    c = Counter(letters).values()
    return sum(n for n in c if n % 2 == 0) + max([n for n in c if n % 2] or [0])
