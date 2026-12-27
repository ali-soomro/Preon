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
    t = 0; stack = []
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] < h:
            b = heights[stack.pop()]
            if stack:
                t += (min(h, heights[stack[-1]]) - b) * (i - stack[-1] - 1)
        if stack and heights[stack[-1]] == h: continue
        stack.append(i)
    return t
