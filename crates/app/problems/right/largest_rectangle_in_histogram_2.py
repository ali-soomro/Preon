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
    stack, best = [], 0
    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            start, high = stack.pop()
            best = max(best, high * (i - start))
        stack.append((start, h))
    for start, high in stack:
        best = max(best, high * (len(heights) - start))
    return best
