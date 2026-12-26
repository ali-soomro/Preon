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
    while l < r:
        best = max(best, (r - l) * min(heights[l], heights[r]))
        if heights[l + 1] > heights[r - 1]:
            l += 1
        else:
            r -= 1
    return best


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
