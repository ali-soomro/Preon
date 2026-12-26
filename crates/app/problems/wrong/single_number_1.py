# Single Number
#
# Every number is in the list exactly twice, except for one that's there once. Return
# that one. Can you do it without storing the numbers you've seen? The list can be
# very long, so counting each number separately is too slow.
#
# [4, 1, 2, 1, 2] -> 4
#
# https://leetcode.com/problems/single-number
# Press Cmd+B to run the tests.


def find_single(numbers):
    return next((a for a, b in zip(numbers, numbers[1:]) if a != b), numbers[0])


# ---- Tests ----


def test_example():
    assert find_single([4, 1, 2, 1, 2]) == 4


def test_at_the_end():
    assert find_single([2, 2, 1]) == 1


def test_one_number():
    assert find_single([1]) == 1


def test_negative_number():
    assert find_single([5, -1, 5]) == -1


def test_zero():
    assert find_single([7, 0, 7]) == 0


def test_long_list():
    assert find_single(list(range(30_000)) + [99_999] + list(range(30_000))) == 99_999
