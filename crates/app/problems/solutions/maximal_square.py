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
    best, above = 0, [0] * (len(grid[0]) + 1)
    for line in grid:
        row = [0]
        for c, cell in enumerate(line): row.append(min(above[c], above[c + 1], row[c]) + 1 if cell == "1" else 0)
        best, above = max(best, max(row)), row
    return best * best
