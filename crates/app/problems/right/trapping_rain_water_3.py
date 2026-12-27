# Trapping Rain Water
#
# Each number is the height of a wall that's 1 wide. After it rains, water stays
# wherever there's something higher on both sides. Return how much stays in total. It
# must be quick for long lists too.
#
# [3, 0, 2] -> 2
#
# https://leetcode.com/problems/trapping-rain-water
# Press Cmd+B to run the tests, which are in tests/test_trapping_rain_water.py.


def water(heights):
    from itertools import accumulate as a
    return sum(min(l, r) - h for l, r, h in zip(a(heights, max), list(a(heights[::-1], max))[::-1], heights))
