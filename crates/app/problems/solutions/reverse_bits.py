# Reverse Bits
#
# Write the number with exactly 32 binary digits, turn those digits around, and return
# the number you get.
#
# 1 -> 2147483648, because the last digit becomes the first
#
# https://leetcode.com/problems/reverse-bits
# Press Cmd+B to run the tests, which are in tests/test_reverse_bits.py.


def reverse_bits(number):
    answer = 0
    for _ in range(32): answer = answer * 2 + number % 2; number //= 2
    return answer
