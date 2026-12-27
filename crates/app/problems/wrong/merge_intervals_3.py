# Merge Intervals
#
# Each interval is [start, end], in no particular order. Join all that overlap or
# touch, and return what's left, ordered by start.
#
# [[1, 3], [2, 6], [8, 10]] -> [[1, 6], [8, 10]]
#
# https://leetcode.com/problems/merge-intervals
# Press Cmd+B to run the tests, which are in tests/test_merge_intervals.py.


def merge(intervals):
    out = []
    for s, e in sorted(intervals, key=lambda x: x[1]):
        if out and s <= out[-1][1]:
            out[-1] = [min(out[-1][0], s), e]
        else:
            out.append([s, e])
    return out
