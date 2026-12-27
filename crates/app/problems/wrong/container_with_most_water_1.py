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
# Press Cmd+B to run the tests, which are in tests/test_container_with_most_water.py.


def most_water(heights):
    l, r, best = 0, len(heights) - 1, 0
    while l < r:
        best = max(best, (r - l) * min(heights[l], heights[r]))
        if heights[l + 1] > heights[r - 1]:
            l += 1
        else:
            r -= 1
    return best
