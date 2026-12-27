# Unique Paths II
#
# Go from the top left to the bottom right of the grid, moving only right or down. A
# cell with 1 is blocked, and one with 0 is free. Return the number of different ways,
# which is 0 if the first or last cell is blocked.
#
# https://leetcode.com/problems/unique-paths-ii
# Press Cmd+B to run the tests, which are in tests/test_unique_paths_ii.py.


def count_paths(grid):
    def count(r, c):
        if r == len(grid) or c == len(grid[0]) or grid[r][c]: return 0
        if r == len(grid) - 1 and c == len(grid[0]) - 1: return 1
        return count(r + 1, c) + count(r, c + 1)
    return count(0, 0)
