# Palindrome Number
#
# Return True if the number reads the same forwards and backwards. A minus sign
# counts, so negative numbers never do. Try it without turning the number into text.
#
# 121 -> True, but -121 -> False
#
# https://leetcode.com/problems/palindrome-number
# Press Cmd+B to run the tests, which are in tests/test_palindrome_number.py.


def is_palindrome(number):
    text = str(number)
    return text[0] == text[-1]
