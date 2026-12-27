# Largest Rectangle in Histogram
#
# The numbers are the heights of bars next to each other, each 1 wide. Find the
# biggest rectangle that fits inside them, and return its area. It must be quick for
# long lists too.
#
# [2, 1, 5, 6, 2, 3] -> 10, using 5 and 6 up to height 5
#
# https://leetcode.com/problems/largest-rectangle-in-histogram
# Press Cmd+B to run the tests, which are in tests/test_largest_rectangle_in_histogram.py.


def largest(heights):
    best, stack = 0, []
    for i, h in enumerate(heights + [0]):
        start = i
        while stack and stack[-1][1] >= h:
            start, height = stack.pop(); best = max(best, height * (i - start))
        stack.append((start, h))
    return best
