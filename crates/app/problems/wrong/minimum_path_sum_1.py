# Minimum Path Sum
#
# Go from the top left to the bottom right of the grid, moving only right or down.
# Return the smallest sum of the numbers on the way, including the first and the last.
#
# [[1, 3, 1], [1, 5, 1], [4, 2, 1]] -> 7, along 1, 3, 1, 1, 1
#
# https://leetcode.com/problems/minimum-path-sum
# Press Cmd+B to run the tests.


def cheapest_path(grid):
    r = c = 0; total = grid[0][0]
    while r < len(grid) - 1 or c < len(grid[0]) - 1:
        if c == len(grid[0]) - 1 or r < len(grid) - 1 and grid[r + 1][c] <= grid[r][c + 1]: r += 1
        else: c += 1
        total += grid[r][c]
    return total


# ---- Tests ----


def test_example():
    assert cheapest_path([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7


def test_two_rows():
    assert cheapest_path([[1, 2, 3], [4, 5, 6]]) == 12


def test_one_number():
    assert cheapest_path([[5]]) == 5


def test_one_row():
    assert cheapest_path([[1, 2, 3]]) == 6


def test_one_column():
    assert cheapest_path([[1], [2], [3]]) == 6


def test_the_smaller_step_isnt_best():
    assert cheapest_path([[1, 2, 1], [1, 9, 1], [1, 9, 1]]) == 6


def test_big_grid():
    assert cheapest_path([[1] * 20 for _ in range(20)]) == 39


def test_only_right_and_down():
    assert cheapest_path([[1, 9, 1, 1, 1], [1, 9, 1, 9, 1], [1, 1, 1, 9, 1]]) == 15
