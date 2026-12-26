# Number of 1 Bits
#
# Return how many ones the number has when it's written in binary.
#
# 11 -> 3, because it's 1011
#
# https://leetcode.com/problems/number-of-1-bits
# Press Cmd+B to run the tests.


def count_ones(number):
    count = 0
    while number: number &= number - 1; count += 1
    return count


# ---- Tests ----


def test_example():
    assert count_ones(11) == 3


def test_only_one():
    assert count_ones(128) == 1


def test_many():
    assert count_ones(2147483645) == 30


def test_zero():
    assert count_ones(0) == 0


def test_all_ones():
    assert count_ones(2 ** 40 - 1) == 40


def test_two():
    assert count_ones(2) == 1
