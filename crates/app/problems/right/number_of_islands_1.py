# Number of Islands
#
# In the grid, "1" is land and "0" is water. Land that connects up, down, left or
# right belongs to the same island. Return the number of islands.
#
# https://leetcode.com/problems/number-of-islands
# Press Cmd+B to run the tests, which are in tests/test_number_of_islands.py.


# The grid is a list of lists, such as [["1", "0"], ["0", "1"]].


def count_islands(grid):
    land = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == "1"}; n = 0
    while land:
        n += 1; q = [land.pop()]
        for r, c in q:
            for p in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if p in land: land.remove(p); q.append(p)
    return n
