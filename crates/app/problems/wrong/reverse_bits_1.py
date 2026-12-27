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
    return int(bin(number)[2:][::-1], 2)
