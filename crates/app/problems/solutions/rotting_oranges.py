# Rotting Oranges
#
# In the grid, 0 is empty, 1 is a fresh orange and 2 is a rotten one. Every minute,
# fresh oranges directly above, below, left or right of a rotten one go rotten too.
# Return how many minutes it takes until none are fresh, or -1 if that never happens.
#
# https://leetcode.com/problems/rotting-oranges
# Press Cmd+B to run the tests.


def minutes(grid):
    fresh = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == 1}
    now, time = [(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == 2], 0
    while fresh and now:
        new = {p for r, c in now for p in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)) if p in fresh}
        fresh -= new; now = new; time += 1
    return -1 if fresh else time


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
