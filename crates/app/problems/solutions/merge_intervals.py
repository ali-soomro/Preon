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
    answer = []
    for a, b in sorted(intervals):
        if answer and a <= answer[-1][1]: answer[-1][1] = max(answer[-1][1], b)
        else: answer.append([a, b])
    return answer
