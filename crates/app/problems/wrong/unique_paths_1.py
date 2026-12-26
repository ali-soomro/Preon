# Unique Paths
#
# A robot is in the top left corner of a grid and can only move right or down. Return
# how many different ways there are to the bottom right corner. Working out the same
# thing again and again is too slow.
#
# 2 rows and 3 columns -> 3
#
# https://leetcode.com/problems/unique-paths
# Press Cmd+B to run the tests.


def paths(rows, columns):
    t = [[1] * columns for _ in range(columns)]
    for r in range(1, rows):
        for c in range(1, columns):
            t[r][c] = t[r - 1][c] + t[r][c - 1]
    return t[rows - 1][columns - 1]


# ---- Tests ----


def test_example():
    assert paths(3, 7) == 28


def test_small():
    assert paths(2, 3) == 3


def test_one_row():
    assert paths(1, 9) == 1


def test_one_cell():
    assert paths(1, 1) == 1


def test_square():
    assert paths(3, 3) == 6


def test_big_grid():
    assert paths(18, 18) == 2_333_606_220


def test_taller_than_wide():
    assert paths(7, 3) == 28


def test_very_big():
    assert paths(35, 35) == 28453041475240576740
