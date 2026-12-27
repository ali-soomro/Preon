# Maximal Square
#
# The grid is a list of texts that hold only "0" and "1". Find the biggest square with
# nothing but ones, and return how many cells it has.
#
# ["111", "111", "011"] -> 4
#
# https://leetcode.com/problems/maximal-square
# Press Cmd+B to run the tests, which are in tests/test_maximal_square.py.


def biggest_square(grid):
    best = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            size = 0
            while r + size < len(grid) and c + size < len(grid[0]) and all(grid[i][j] == "1" for i in range(r, r + size + 1) for j in range(c, c + size + 1)): size += 1
            best = max(best, size)
    return best * best
