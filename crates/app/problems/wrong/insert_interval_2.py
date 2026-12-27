# Insert Interval
#
# Each interval is [start, end]. They're in order and don't overlap. Add the new one,
# joining any that now overlap or touch, and return the list, still in order.
#
# [[1, 3], [6, 9]] and [2, 5] -> [[1, 5], [6, 9]]
#
# https://leetcode.com/problems/insert-interval
# Press Cmd+B to run the tests, which are in tests/test_insert_interval.py.


def insert(intervals, new):
    joined = [iv for iv in intervals if iv[0] <= new[1] and iv[1] >= new[0]]
    if not joined:
        if intervals and new[1] < intervals[0][0]:
            return [new] + intervals
        return intervals + [new]
    both = [min(new[0], joined[0][0]), max(new[1], joined[-1][1])]
    at = intervals.index(joined[0])
    return intervals[:at] + [both] + intervals[at + len(joined):]
