# Merge Sorted Array
#
# Both lists are in order. The first has m numbers followed by n zeros that only make
# room, and the second has n numbers. Merge them all into the first list, in order, by
# changing it without returning anything.
#
# [1, 2, 3, 0, 0, 0] and [2, 5, 6] becomes [1, 2, 2, 3, 5, 6]
#
# https://leetcode.com/problems/merge-sorted-array
# Press Cmd+B to run the tests.


def merge(first, m, second, n):
    while n:
        if m and first[m - 1] > second[n - 1]: first[m + n - 1] = first[m - 1]; m -= 1
        else: first[m + n - 1] = second[n - 1]; n -= 1


# ---- Tests ----


def after(first, m, second, n):
    merge(first, m, second, n)
    return first


def test_example():
    assert after([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3) == [1, 2, 2, 3, 5, 6]


def test_only_room():
    assert after([0], 0, [1], 1) == [1]


def test_second_is_smaller():
    assert after([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3) == [1, 2, 3, 4, 5, 6]


def test_real_zeros():
    assert after([-3, 0, 9, 0, 0], 3, [-4, 0], 2) == [-4, -3, 0, 0, 9]


def test_second_is_empty():
    assert after([2, 0], 1, [1], 1) == [1, 2]
    assert after([1], 1, [], 0) == [1]
