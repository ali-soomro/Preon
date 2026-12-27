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
    best = [float("inf")] * len(grid[0]); best[0] = 0
    for row in grid:
        for c, n in enumerate(row): best[c] = n + min(best[c], best[c - 1] if c else float("inf"))
    return best[-1]
