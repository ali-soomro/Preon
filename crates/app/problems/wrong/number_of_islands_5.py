# Number of Islands
#
# In the grid, "1" is land and "0" is water. Land that connects up, down, left or
# right belongs to the same island. Return the number of islands.
#
# https://leetcode.com/problems/number-of-islands
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def cells(rows):
    return [list(row) for row in rows]


def test_example():
    assert count_islands(cells(["11000", "11000", "00100", "00011"])) == 3


def test_one_island():
    assert count_islands(cells(["11110", "11010", "11000", "00000"])) == 1


def test_only_water():
    assert count_islands(cells(["000", "000"])) == 0


def test_corners_dont_connect():
    assert count_islands(cells(["101", "010", "101"])) == 5


def test_ring():
    assert count_islands(cells(["111", "101", "111"])) == 1


def test_joined_from_the_left():
    assert count_islands(cells(["01", "11"])) == 1


def test_joined_from_below():
    assert count_islands(cells(["101", "111"])) == 1
