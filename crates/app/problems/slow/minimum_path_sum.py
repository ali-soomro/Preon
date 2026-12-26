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
    def best(r, c):
        if r == len(grid) or c == len(grid[0]): return float("inf")
        if r == len(grid) - 1 and c == len(grid[0]) - 1: return grid[r][c]
        return grid[r][c] + min(best(r + 1, c), best(r, c + 1))
    return best(0, 0)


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
