# Unique Paths II
#
# Go from the top left to the bottom right of the grid, moving only right or down. A
# cell with 1 is blocked, and one with 0 is free. Return the number of different ways,
# which is 0 if the first or last cell is blocked.
#
# https://leetcode.com/problems/unique-paths-ii
# Press Cmd+B to run the tests, which are in tests/test_unique_paths_ii.py.


def count_paths(grid):
    ways = [1] + [0] * (len(grid[0]) - 1)
    for row in grid:
        for c, blocked in enumerate(row): ways[c] = 0 if blocked else ways[c] + (ways[c - 1] if c else 0)
    return ways[-1]
