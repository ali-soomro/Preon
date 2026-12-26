# Pow(x, n)
#
# Return x to the power of n, without ** or pow. n is a whole number, and can be
# negative. It must be quick even when n is in the billions, so multiplying n times
# isn't enough.
#
# 2 and 10 -> 1024, and 2 and -2 -> 0.25
#
# https://leetcode.com/problems/powx-n
# Press Cmd+B to run the tests.


def power(x, n):
    if n < 0: return 1 / power(x, -n)
    answer = 1
    while n:
        if n % 2: answer *= x
        x *= x; n //= 2
    return answer


# ---- Tests ----


def test_example():
    assert power(2, 10) == 1024


def test_negative_power():
    assert power(2, -2) == 0.25


def test_fraction():
    assert round(power(2.1, 3), 5) == 9.261


def test_to_the_power_of_zero():
    assert power(5, 0) == 1


def test_negative_number():
    assert power(-2, 3) == -8


def test_both_negative():
    assert power(-2, -3) == -0.125


def test_odd_power():
    assert power(3, 7) == 2187


def test_billions():
    assert power(1, 2_000_000_001) == 1
    assert power(-1, 2_000_000_001) == -1
