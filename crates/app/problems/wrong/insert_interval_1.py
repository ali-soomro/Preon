# Insert Interval
#
# Each interval is [start, end]. They're in order and don't overlap. Add the new one,
# joining any that now overlap or touch, and return the list, still in order.
#
# [[1, 3], [6, 9]] and [2, 5] -> [[1, 5], [6, 9]]
#
# https://leetcode.com/problems/insert-interval
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(insert([[1, 3], [6, 9]], [2, 5])) == [[1, 5], [6, 9]]


def test_joins_several():
    assert plain(insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8])) == [[1, 2], [3, 10], [12, 16]]


def test_first_one():
    assert plain(insert([], [5, 7])) == [[5, 7]]


def test_fits_inside():
    assert plain(insert([[1, 9]], [2, 3])) == [[1, 9]]


def test_at_the_start():
    assert plain(insert([[5, 6]], [1, 2])) == [[1, 2], [5, 6]]


def test_at_the_end():
    assert plain(insert([[1, 2]], [5, 6])) == [[1, 2], [5, 6]]


def test_touching():
    assert plain(insert([[1, 2], [6, 8]], [2, 6])) == [[1, 8]]


def test_new_one_starts_earlier():
    assert plain(insert([[3, 5]], [1, 4])) == [[1, 5]]


def test_in_between():
    assert plain(insert([[1, 2], [8, 9], [12, 14]], [4, 5])) == [[1, 2], [4, 5], [8, 9], [12, 14]]
