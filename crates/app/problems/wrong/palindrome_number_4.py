# Palindrome Number
#
# Return True if the number reads the same forwards and backwards. A minus sign
# counts, so negative numbers never do. Try it without turning the number into text.
#
# 121 -> True, but -121 -> False
#
# https://leetcode.com/problems/palindrome-number
# Press Cmd+B to run the tests.


def is_palindrome(n):
    if n<0: return False
    while n>9:
        s=str(n)
        if s[0]!=s[-1]: return False
        n=int(s[1:-1] or 0)
    return True


# ---- Tests ----


def test_example():
    assert is_palindrome(121) == True


def test_negative():
    assert is_palindrome(-121) == False


def test_ends_with_zero():
    assert is_palindrome(10) == False


def test_zero():
    assert is_palindrome(0) == True


def test_even_length():
    assert is_palindrome(1221) == True


def test_nearly():
    assert is_palindrome(1231) == False


def test_zeros_inside():
    assert is_palindrome(1000021) == False
