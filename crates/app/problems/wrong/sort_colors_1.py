# Sort Colors
#
# The list contains only 0, 1 and 2. Put it in order by changing the list itself,
# without returning anything. Don't use sort or sorted. Can you do it in one pass?
#
# [2, 0, 1] becomes [0, 1, 2]
#
# https://leetcode.com/problems/sort-colors
# Press Cmd+B to run the tests, which are in tests/test_sort_colors.py.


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
