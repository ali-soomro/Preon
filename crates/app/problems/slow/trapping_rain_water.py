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
    total = 0
    for i in range(len(heights)):
        left = right = 0
        for h in heights[:i + 1]: left = max(left, h)
        for h in heights[i:]: right = max(right, h)
        total += min(left, right) - heights[i]
    return total
