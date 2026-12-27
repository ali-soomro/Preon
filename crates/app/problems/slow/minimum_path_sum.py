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
    def best(r, c):
        if r == len(grid) or c == len(grid[0]): return float("inf")
        if r == len(grid) - 1 and c == len(grid[0]) - 1: return grid[r][c]
        return grid[r][c] + min(best(r + 1, c), best(r, c + 1))
    return best(0, 0)
