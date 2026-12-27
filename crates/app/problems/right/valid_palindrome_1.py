# Valid Palindrome
#
# Return True if the text reads the same forwards and backwards. Only letters and
# digits count, and capitals don't matter.
#
# "A man, a plan, a canal: Panama" -> True
#
# https://leetcode.com/problems/valid-palindrome
# Press Cmd+B to run the tests, which are in tests/test_valid_palindrome.py.


def is_palindrome(text):
    t = [c for c in text.lower() if c.isalnum()]
    return t == t[::-1]
