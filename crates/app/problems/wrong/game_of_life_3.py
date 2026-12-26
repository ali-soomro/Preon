# Game of Life
#
# Each cell is alive (1) or dead (0), and has up to eight neighbours, also diagonally.
# All cells change at the same moment: a live cell stays alive with two or three live
# neighbours, a dead one comes alive with exactly three, and every other cell is dead.
# Change the grid itself to the next step, without returning anything.
#
# https://leetcode.com/problems/game-of-life
# Press Cmd+B to run the tests.


def next_step(g):
    o=[r[:] for r in g]
    for r in range(len(g)):
        for c in range(len(g[0])):
            n=sum(o[y][x] for y in range(max(0,r-1),min(len(g),r+2)) for x in range(max(0,c-1),min(len(g[0]),c+2)))-o[r][c]
            g[r][c]=int(n==3 or (o[r][c] and 2<=n<=4))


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
