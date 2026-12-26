# Rotting Oranges
#
# In the grid, 0 is empty, 1 is a fresh orange and 2 is a rotten one. Every minute,
# fresh oranges directly above, below, left or right of a rotten one go rotten too.
# Return how many minutes it takes until none are fresh, or -1 if that never happens.
#
# https://leetcode.com/problems/rotting-oranges
# Press Cmd+B to run the tests.


def minutes(grid):
    def go(r, c, t):
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and (grid[r][c] == 1 or grid[r][c] > t + 3):
            grid[r][c] = t + 3
            go(r + 1, c, t + 1); go(r - 1, c, t + 1); go(r, c + 1, t + 1); go(r, c - 1, t + 1)
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 2:
                for a, b in ((r + 1, c), (r, c + 1), (r, c - 1), (r - 1, c)): go(a, b, 1)
    flat = [x for row in grid for x in row]
    if 1 in flat: return -1
    return max(0, max(flat) - 3)


# ---- Tests ----


def test_example():
    assert minutes([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4


def test_out_of_reach():
    assert minutes([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1


def test_none_fresh():
    assert minutes([[0, 2]]) == 0


def test_no_oranges():
    assert minutes([[0]]) == 0


def test_from_two_sides():
    assert minutes([[2, 1, 1, 1, 2]]) == 2


def test_only_fresh():
    assert minutes([[1]]) == -1


def test_upwards():
    assert minutes([[1], [2]]) == 1
