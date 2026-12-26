# Sqrt(x)
#
# Return the square root of the number, rounded down. Work it out yourself, without **
# or the math module. It must be quick for very big numbers too.
#
# 8 -> 2, because 2 * 2 is 4 and 3 * 3 is already 9
#
# https://leetcode.com/problems/sqrtx
# Press Cmd+B to run the tests.


def whole_root(number):
    low, high = 0, number + 1
    while high - low > 1:
        middle = (low + high) // 2
        if middle * middle <= number: low = middle
        else: high = middle
    return low


# ---- Tests ----


def test_example():
    assert whole_root(8) == 2


def test_exact():
    assert whole_root(4) == 2


def test_zero():
    assert whole_root(0) == 0


def test_one():
    assert whole_root(1) == 1


def test_just_below():
    assert whole_root(2147395599) == 46339


def test_just_there():
    assert whole_root(2147395600) == 46340


def test_very_big():
    assert whole_root(10 ** 18 - 1) == 999_999_999
