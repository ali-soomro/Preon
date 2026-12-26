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
    total = 0
    for i in range(len(heights)):
        left = right = 0
        for h in heights[:i + 1]: left = max(left, h)
        for h in heights[i:]: right = max(right, h)
        total += min(left, right) - heights[i]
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
