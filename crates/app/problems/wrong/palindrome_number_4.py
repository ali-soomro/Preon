# Palindrome Number
#
# Return True if the number reads the same forwards and backwards. A minus sign
# counts, so negative numbers never do. Try it without turning the number into text.
#
# 121 -> True, but -121 -> False
#
# https://leetcode.com/problems/palindrome-number
# Press Cmd+B to run the tests, which are in tests/test_palindrome_number.py.


def is_palindrome(n):
    if n<0: return False
    while n>9:
        s=str(n)
        if s[0]!=s[-1]: return False
        n=int(s[1:-1] or 0)
    return True
