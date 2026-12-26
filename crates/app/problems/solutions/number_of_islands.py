# Number of Islands
#
# In the grid, "1" is land and "0" is water. Land that connects up, down, left or
# right belongs to the same island. Return the number of islands.
#
# https://leetcode.com/problems/number-of-islands
# Press Cmd+B to run the tests.


# The grid is a list of lists, such as [["1", "0"], ["0", "1"]].


def count_islands(grid):
    land = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == "1"}
    count = 0
    while land:
        count += 1; waiting = [land.pop()]
        while waiting:
            r, c = waiting.pop()
            for p in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if p in land: land.remove(p); waiting.append(p)
    return count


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
