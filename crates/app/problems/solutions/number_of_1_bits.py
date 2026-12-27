# Number of 1 Bits
#
# Return how many ones the number has when it's written in binary.
#
# 11 -> 3, because it's 1011
#
# https://leetcode.com/problems/number-of-1-bits
# Press Cmd+B to run the tests, which are in tests/test_number_of_1_bits.py.


def count_ones(number):
    count = 0
    while number: number &= number - 1; count += 1
    return count
