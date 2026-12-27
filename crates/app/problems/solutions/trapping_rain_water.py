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
    low, high, a, b, total = 0, len(heights) - 1, 0, 0, 0
    while low < high:
        if heights[low] < heights[high]: a = max(a, heights[low]); total += a - heights[low]; low += 1
        else: b = max(b, heights[high]); total += b - heights[high]; high -= 1
    return total
