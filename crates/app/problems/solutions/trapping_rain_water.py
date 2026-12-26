# Trapping Rain Water
#
# Each number is the height of a wall that's 1 wide. After it rains, water stays
# wherever there's something higher on both sides. Return how much stays in total. It
# must be quick for long lists too.
#
# [3, 0, 2] -> 2
#
# https://leetcode.com/problems/trapping-rain-water
# Press Cmd+B to run the tests.


def water(heights):
    low, high, a, b, total = 0, len(heights) - 1, 0, 0, 0
    while low < high:
        if heights[low] < heights[high]: a = max(a, heights[low]); total += a - heights[low]; low += 1
        else: b = max(b, heights[high]); total += b - heights[high]; high -= 1
    return total


# ---- Tests ----


def test_example():
    assert water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6


def test_one_big_gap():
    assert water([4, 2, 0, 3, 2, 5]) == 9


def test_only_up():
    assert water([1, 2, 3]) == 0


def test_nothing_there():
    assert water([]) == 0


def test_flat():
    assert water([2, 2, 2]) == 0


def test_long_wall():
    assert water([60_000] + [0] * 59_998 + [1]) == 59_998


def test_two_equal_walls():
    assert water([3, 3, 1, 5]) == 2
