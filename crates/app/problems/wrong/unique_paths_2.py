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
    from math import factorial as f
    return int(f(rows + columns - 2) / (f(rows - 1) * f(columns - 1)))
