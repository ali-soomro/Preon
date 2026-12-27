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
    intervals = sorted(intervals)
    out = [list(intervals[0])]
    for i in range(1, len(intervals)):
        if intervals[i][0] <= intervals[i - 1][1]:
            out[-1][1] = max(out[-1][1], intervals[i][1])
        else:
            out.append(list(intervals[i]))
    return out
