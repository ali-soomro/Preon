# Factorial Trailing Zeroes
#
# Multiply all the numbers from 1 to n. How many zeros does the result end with? The
# result itself quickly gets far too big to work out.
#
# 5 -> 1, because 1 * 2 * 3 * 4 * 5 = 120
#
# https://leetcode.com/problems/factorial-trailing-zeroes
# Press Cmd+B to run the tests.


def trailing_zeros(n):
    result, count = 1, 0
    for i in range(2, n + 1): result *= i
    while result % 10 == 0: result //= 10; count += 1
    return count


# ---- Tests ----


def test_example():
    assert trailing_zeros(5) == 1


def test_none():
    assert trailing_zeros(3) == 0


def test_nothing_to_multiply():
    assert trailing_zeros(0) == 0


def test_twenty_five():
    assert trailing_zeros(25) == 6


def test_thirty():
    assert trailing_zeros(30) == 7


def test_a_hundred():
    assert trailing_zeros(100) == 24


def test_very_big():
    assert trailing_zeros(1_000_000) == 249_998
