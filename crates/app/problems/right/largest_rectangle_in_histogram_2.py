# Largest Rectangle in Histogram
#
# The numbers are the heights of bars next to each other, each 1 wide. Find the
# biggest rectangle that fits inside them, and return its area. It must be quick for
# long lists too.
#
# [2, 1, 5, 6, 2, 3] -> 10, using 5 and 6 up to height 5
#
# https://leetcode.com/problems/largest-rectangle-in-histogram
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    assert largest([2, 1, 5, 6, 2, 3]) == 10


def test_two_bars():
    assert largest([2, 4]) == 4


def test_low_but_wide():
    assert largest([1, 1, 1, 1, 3]) == 5


def test_one_bar():
    assert largest([7]) == 7


def test_with_a_gap():
    assert largest([5, 0, 5]) == 5


def test_rising():
    assert largest([1, 2, 3, 4, 5]) == 9


def test_long_row():
    assert largest(list(range(1, 40_001))) == 400_020_000


def test_low_in_the_middle():
    assert largest([2, 1, 2]) == 3
