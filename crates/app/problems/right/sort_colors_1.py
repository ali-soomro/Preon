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
    n = [colors.count(i) for i in range(3)]
    colors[:] = [0] * n[0] + [1] * n[1] + [2] * n[2]
