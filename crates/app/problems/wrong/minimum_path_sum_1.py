# Minimum Path Sum
#
# Go from the top left to the bottom right of the grid, moving only right or down.
# Return the smallest sum of the numbers on the way, including the first and the last.
#
# [[1, 3, 1], [1, 5, 1], [4, 2, 1]] -> 7, along 1, 3, 1, 1, 1
#
# https://leetcode.com/problems/minimum-path-sum
# Press Cmd+B to run the tests, which are in tests/test_minimum_path_sum.py.


def cheapest_path(grid):
    r = c = 0; total = grid[0][0]
    while r < len(grid) - 1 or c < len(grid[0]) - 1:
        if c == len(grid[0]) - 1 or r < len(grid) - 1 and grid[r + 1][c] <= grid[r][c + 1]: r += 1
        else: c += 1
        total += grid[r][c]
    return total
