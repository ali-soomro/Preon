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
    s, e, rest = new[0], new[1], []
    for a, b in intervals:
        if a <= new[0] <= b or a <= new[1] <= b:
            s, e = min(s, a), max(e, b)
        else:
            rest.append([a, b])
    out = [iv for iv in rest if iv[1] < s] + [[s, e]] + [iv for iv in rest if iv[0] >= s]
    return out
