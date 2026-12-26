# Sort Colors
#
# The list contains only 0, 1 and 2. Put it in order by changing the list itself,
# without returning anything. Don't use sort or sorted. Can you do it in one pass?
#
# [2, 0, 1] becomes [0, 1, 2]
#
# https://leetcode.com/problems/sort-colors
# Press Cmd+B to run the tests.


def sort_colors(colors):
    lo = mid = 0
    hi = len(colors) - 1
    while mid <= hi:
        if colors[mid] == 0:
            colors[lo], colors[mid] = colors[mid], colors[lo]
            lo += 1; mid += 1
        elif colors[mid] == 1:
            mid += 1
        else:
            colors[mid], colors[hi] = colors[hi], colors[mid]
            hi -= 1; mid += 1


# ---- Tests ----


def after(colors):
    sort_colors(colors)
    return colors


def test_example():
    assert after([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]


def test_one_of_each():
    assert after([2, 0, 1]) == [0, 1, 2]


def test_backwards():
    assert after([2, 2, 1, 1, 0, 0]) == [0, 0, 1, 1, 2, 2]


def test_two_colors():
    assert after([2, 0]) == [0, 2]


def test_one_missing():
    assert after([1, 0, 1, 0]) == [0, 0, 1, 1]


def test_swapped_one_counts_too():
    assert after([1, 2, 0]) == [0, 1, 2]
