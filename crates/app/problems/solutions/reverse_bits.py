# Reverse Bits
#
# Write the number with exactly 32 binary digits, turn those digits around, and return
# the number you get.
#
# 1 -> 2147483648, because the last digit becomes the first
#
# https://leetcode.com/problems/reverse-bits
# Press Cmd+B to run the tests.


def reverse_bits(number):
    answer = 0
    for _ in range(32): answer = answer * 2 + number % 2; number //= 2
    return answer


# ---- Tests ----


def test_example():
    assert reverse_bits(43261596) == 964176192


def test_nearly_all_ones():
    assert reverse_bits(4294967293) == 3221225471


def test_zero():
    assert reverse_bits(0) == 0


def test_one():
    assert reverse_bits(1) == 2 ** 31


def test_only_the_first():
    assert reverse_bits(2 ** 31) == 1


def test_all_ones():
    assert reverse_bits(2 ** 32 - 1) == 2 ** 32 - 1
