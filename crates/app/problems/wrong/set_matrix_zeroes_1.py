# Set Matrix Zeroes
#
# Wherever there's a 0 in the grid, make its whole row and column 0. Only the zeros
# that were there from the start count. Change the grid itself, without returning
# anything.
#
# [[1, 0], [1, 1]] becomes [[0, 0], [1, 0]]
#
# https://leetcode.com/problems/set-matrix-zeroes
# Press Cmd+B to run the tests.


def spread_zeros(grid):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 0:
                for i in range(len(grid)): grid[i][c] = 0
                for i in range(len(grid[0])): grid[r][i] = 0


# ---- Tests ----


def after(grid):
    spread_zeros(grid)
    return grid


def test_example():
    assert after([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]


def test_two_zeros():
    assert after([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]) == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]


def test_one_row():
    assert after([[1, 0, 3]]) == [[0, 0, 0]]


def test_one_column():
    assert after([[1], [0]]) == [[0], [0]]


def test_in_the_corner():
    assert after([[1, 2], [3, 0]]) == [[1, 0], [0, 0]]


def test_no_zeros():
    assert after([[1, 0]]) == [[0, 0]]
    assert after([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]


def test_only_the_first_column():
    assert after([[1, 0], [1, 1]]) == [[0, 0], [1, 0]]


def test_negative_numbers():
    assert after([[-1, 2], [3, 0]]) == [[-1, 0], [0, 0]]
    assert after([[-1, 2], [3, 4]]) == [[-1, 2], [3, 4]]
