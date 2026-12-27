# Unique Paths
#
# A robot is in the top left corner of a grid and can only move right or down. Return
# how many different ways there are to the bottom right corner. Working out the same
# thing again and again is too slow.
#
# 2 rows and 3 columns -> 3
#
# https://leetcode.com/problems/unique-paths
# Press Cmd+B to run the tests, which are in tests/test_unique_paths.py.


def paths(rows, columns):
    t = [[1] * columns for _ in range(columns)]
    for r in range(1, rows):
        for c in range(1, columns):
            t[r][c] = t[r - 1][c] + t[r][c - 1]
    return t[rows - 1][columns - 1]
