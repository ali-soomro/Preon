# Game of Life
#
# Each cell is alive (1) or dead (0), and has up to eight neighbours, also diagonally.
# All cells change at the same moment: a live cell stays alive with two or three live
# neighbours, a dead one comes alive with exactly three, and every other cell is dead.
# Change the grid itself to the next step, without returning anything.
#
# https://leetcode.com/problems/game-of-life
# Press Cmd+B to run the tests, which are in tests/test_game_of_life.py.


def next_step(grid):
    old = [row[:] for row in grid]
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            near = sum(old[i][j] for i, j in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)) if 0 <= i < len(grid) and 0 <= j < len(grid[0]))
            grid[r][c] = int(near == 3 or near == 2 and old[r][c] == 1)
