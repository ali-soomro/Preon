# Unique Paths II
#
# Go from the top left to the bottom right of the grid, moving only right or down. A
# cell with 1 is blocked, and one with 0 is free. Return the number of different ways,
# which is 0 if the first or last cell is blocked.
#
# https://leetcode.com/problems/unique-paths-ii
# Press Cmd+B to run the tests, which are in tests/test_unique_paths_ii.py.


def count_paths(grid):
    ways = [[1] * len(grid[0]) for _ in grid]
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c]: ways[r][c] = 0
            elif r and c: ways[r][c] = ways[r - 1][c] + ways[r][c - 1]
    return ways[-1][-1]
