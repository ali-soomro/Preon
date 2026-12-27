# Number of Islands
#
# In the grid, "1" is land and "0" is water. Land that connects up, down, left or
# right belongs to the same island. Return the number of islands.
#
# https://leetcode.com/problems/number-of-islands
# Press Cmd+B to run the tests, which are in tests/test_number_of_islands.py.


# The grid is a list of lists, such as [["1", "0"], ["0", "1"]].


def count_islands(grid):
    n = 0
    for r, row in enumerate(grid):
        for c, x in enumerate(row):
            if x == "1" and not (r and grid[r - 1][c] == "1") and not (c and row[c - 1] == "1"):
                n += 1
    return n
