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
    low, i, high = 0, 0, len(colors) - 1
    while i <= high:
        if colors[i] == 0: colors[low], colors[i] = colors[i], colors[low]; low += 1; i += 1
        elif colors[i] == 2: colors[high], colors[i] = colors[i], colors[high]; high -= 1
        else: i += 1
