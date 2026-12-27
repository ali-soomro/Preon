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
    start, end = new
    before = [i for i in intervals if i[1] < start]
    after = [i for i in intervals if i[0] > end]
    for a, b in intervals[len(before):len(intervals) - len(after)]:
        start, end = min(start, a), max(end, b)
    return before + [[start, end]] + after
