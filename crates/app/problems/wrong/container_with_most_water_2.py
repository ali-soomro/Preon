# Container With Most Water
#
# The numbers are the heights of thin walls, one step apart. Choose two walls to hold
# water between them. The water is as high as the lower wall and as wide as the
# distance between them. Return the most they can hold. It must be quick for long
# lists too.
#
# [1, 8, 6, 2, 5, 4, 8, 3, 7] -> 49: height 7, width 7
#
# https://leetcode.com/problems/container-with-most-water
# Press Cmd+B to run the tests.


def most_water(heights):
    l, r, best = 0, len(heights) - 1, 0
    for i in range(len(heights)):
        j = len(heights) - 1 - i
        if heights[i] > heights[l] and i < r: l = i
        if heights[j] > heights[r] and j > l: r = j
        best = max(best, (r - l) * min(heights[l], heights[r]))
    return max(best, (len(heights) - 1) * min(heights[0], heights[-1]))


# ---- Tests ----


def test_example():
    assert most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_two_walls():
    assert most_water([1, 1]) == 1


def test_not_the_highest():
    assert most_water([1, 2, 4, 3]) == 4


def test_far_apart():
    assert most_water([4, 3, 2, 1, 4]) == 16


def test_long_row():
    assert most_water([1] * 60_000) == 59_999


def test_both_walls_inside():
    assert most_water([1, 9, 8, 1]) == 8
