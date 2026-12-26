# Game of Life
#
# Each cell is alive (1) or dead (0), and has up to eight neighbours, also diagonally.
# All cells change at the same moment: a live cell stays alive with two or three live
# neighbours, a dead one comes alive with exactly three, and every other cell is dead.
# Change the grid itself to the next step, without returning anything.
#
# https://leetcode.com/problems/game-of-life
# Press Cmd+B to run the tests.


def next_step(grid):
    old = [row[:] for row in grid]
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            near = sum(old[i][j] for i, j in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)) if 0 <= i < len(grid) and 0 <= j < len(grid[0]))
            grid[r][c] = int(near == 3 or near == 2 and old[r][c] == 1)


# ---- Tests ----


def after(grid):
    next_step(grid)
    return grid


def test_example():
    assert after([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]) == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]


def test_three_make_a_fourth():
    assert after([[1, 1], [1, 0]]) == [[1, 1], [1, 1]]


def test_turning_line():
    assert after([[0, 1, 0], [0, 1, 0], [0, 1, 0]]) == [[0, 0, 0], [1, 1, 1], [0, 0, 0]]


def test_lonely():
    assert after([[1]]) == [[0]]


def test_crowded():
    assert after([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]


def test_one_row():
    assert after([[1, 1, 1, 0]]) == [[0, 1, 0, 0]]


def test_four_neighbours_are_too_many():
    assert after([[0, 1, 0], [1, 1, 1], [0, 1, 0]]) == [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
