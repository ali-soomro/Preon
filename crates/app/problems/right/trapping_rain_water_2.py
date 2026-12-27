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
    l, r, t = 0, len(heights) - 1, 0
    top = 0
    while l < r:
        if heights[l] < heights[r]: low = heights[l]; l += 1
        else: low = heights[r]; r -= 1
        top = max(top, low); t += top - low
    return t
