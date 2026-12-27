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
    out, i, n = [], 0, len(intervals)
    while i < n and intervals[i][1] < new[0]:
        out.append(intervals[i])
        i += 1
    if i < n and intervals[i][0] <= new[1]:
        start, end = intervals[i][0], new[1]
        while i < n and intervals[i][0] <= new[1]:
            end = max(end, intervals[i][1])
            i += 1
        out.append([start, end])
    else:
        out.append(new)
    return out + intervals[i:]
