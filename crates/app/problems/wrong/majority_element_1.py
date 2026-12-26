# Majority Element
#
# One number appears more often than all the others put together. Return it.
#
# [3, 2, 3] -> 3
#
# https://leetcode.com/problems/majority-element
# Press Cmd+B to run the tests.


def majority(numbers):
    best, count = None, 0
    for n in numbers:
        if not best or count == 0:
            best, count = n, 1
        elif n == best:
            count += 1
        else:
            count -= 1
    return best


# ---- Tests ----


def test_example():
    assert majority([2, 2, 1, 1, 1, 2, 2]) == 2


def test_three():
    assert majority([3, 2, 3]) == 3


def test_one_number():
    assert majority([9]) == 9


def test_not_at_the_start():
    assert majority([1, 1, 5, 5, 5]) == 5


def test_negative():
    assert majority([-1, 4, -1]) == -1


def test_not_at_the_end():
    assert majority([1, 1, 2]) == 1


def test_spread_out():
    assert majority([6, 5, 6, 4, 6, 6, 5]) == 6


def test_zero_counts():
    assert majority([0, 0, 1]) == 0
