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
    t = 0; i = 0
    while i < len(heights) - 1:
        j = next((k for k in range(i + 1, len(heights)) if heights[k] >= heights[i]), None)
        if j is None: j = max(range(i + 1, len(heights)), key=lambda k: heights[k])
        t += sum(max(0, min(heights[i], heights[j]) - h) for h in heights[i + 1:j]); i = j
    return t
