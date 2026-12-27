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
    for s, e in sorted(intervals):
        if out and s <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out
