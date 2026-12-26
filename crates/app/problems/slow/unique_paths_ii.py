# Unique Paths II
#
# Go from the top left to the bottom right of the grid, moving only right or down. A
# cell with 1 is blocked, and one with 0 is free. Return the number of different ways,
# which is 0 if the first or last cell is blocked.
#
# https://leetcode.com/problems/unique-paths-ii
# Press Cmd+B to run the tests.


def count_paths(grid):
    def count(r, c):
        if r == len(grid) or c == len(grid[0]) or grid[r][c]: return 0
        if r == len(grid) - 1 and c == len(grid[0]) - 1: return 1
        return count(r + 1, c) + count(r, c + 1)
    return count(0, 0)


# ---- Tests ----


def test_example():
    assert count_paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2


def test_two_by_two():
    assert count_paths([[0, 1], [0, 0]]) == 1


def test_start_is_blocked():
    assert count_paths([[1, 0], [0, 0]]) == 0


def test_end_is_blocked():
    assert count_paths([[0, 0], [0, 1]]) == 0


def test_blocked_row():
    assert count_paths([[0, 1, 0]]) == 0


def test_nothing_blocked():
    assert count_paths([[0] * 7 for _ in range(3)]) == 28


def test_blocked_edge():
    assert count_paths([[0, 1, 0], [0, 0, 0]]) == 1


def test_one_cell():
    assert count_paths([[0]]) == 1


def test_big_grid():
    assert count_paths([[0] * 18 for _ in range(18)]) == 2_333_606_220


def test_blocked_in_the_first_column():
    assert count_paths([[0, 0], [1, 0], [0, 0]]) == 1
