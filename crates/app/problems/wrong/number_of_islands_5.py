# Number of Islands
#
# In the grid, "1" is land and "0" is water. Land that connects up, down, left or
# right belongs to the same island. Return the number of islands.
#
# https://leetcode.com/problems/number-of-islands
# Press Cmd+B to run the tests, which are in tests/test_number_of_islands.py.


# The grid is a list of lists, such as [["1", "0"], ["0", "1"]].


def count_islands(grid):
    def sink(r, c):
        if r < len(grid) and c < len(grid[0]) and grid[r][c] == "1":
            grid[r][c] = "0"
            sink(r + 1, c); sink(r, c + 1); sink(r - 1, c); sink(r, c - 1)
    n = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "1":
                n += 1; sink(r, c)
    return n
