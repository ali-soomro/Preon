# Merge Intervals
#
# Each interval is [start, end], in no particular order. Join all that overlap or
# touch, and return what's left, ordered by start.
#
# [[1, 3], [2, 6], [8, 10]] -> [[1, 6], [8, 10]]
#
# https://leetcode.com/problems/merge-intervals
# Press Cmd+B to run the tests.


def merge(intervals):
    intervals = sorted(intervals)
    out = [list(intervals[0])]
    for i in range(1, len(intervals)):
        if intervals[i][0] <= intervals[i - 1][1]:
            out[-1][1] = max(out[-1][1], intervals[i][1])
        else:
            out.append(list(intervals[i]))
    return out


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(merge([[1, 3], [2, 6], [8, 10], [15, 18]])) == [[1, 6], [8, 10], [15, 18]]


def test_touching():
    assert plain(merge([[1, 4], [4, 5]])) == [[1, 5]]


def test_one_inside_another():
    assert plain(merge([[1, 9], [2, 3]])) == [[1, 9]]


def test_not_in_order():
    assert plain(merge([[6, 8], [1, 2], [7, 9]])) == [[1, 2], [6, 9]]


def test_one_interval():
    assert plain(merge([[3, 3]])) == [[3, 3]]


def test_chain():
    assert plain(merge([[1, 3], [5, 7], [2, 5]])) == [[1, 7]]


def test_two_inside_a_big_one():
    assert plain(merge([[1, 9], [2, 3], [4, 5]])) == [[1, 9]]


def test_big_one_comes_last():
    assert plain(merge([[2, 3], [4, 5], [1, 9]])) == [[1, 9]]


def test_next_to_each_other():
    assert plain(merge([[1, 2], [3, 4]])) == [[1, 2], [3, 4]]
