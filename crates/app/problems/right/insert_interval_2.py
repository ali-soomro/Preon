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
    out = []
    for i, iv in enumerate(intervals):
        if new[1] < iv[0]:
            out.append(new)
            return out + intervals[i:]
        elif new[0] > iv[1]:
            out.append(iv)
        else:
            new = [min(new[0], iv[0]), max(new[1], iv[1])]
    out.append(new)
    return out
