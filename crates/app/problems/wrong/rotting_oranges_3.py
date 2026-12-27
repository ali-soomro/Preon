# Rotting Oranges
#
# In the grid, 0 is empty, 1 is a fresh orange and 2 is a rotten one. Every minute,
# fresh oranges directly above, below, left or right of a rotten one go rotten too.
# Return how many minutes it takes until none are fresh, or -1 if that never happens.
#
# https://leetcode.com/problems/rotting-oranges
# Press Cmd+B to run the tests, which are in tests/test_rotting_oranges.py.


def minutes(grid):
    q = [(r, c, 0) for r, row in enumerate(grid) for c, x in enumerate(row) if x == 2]
    t = 0
    for r, c, t in q:
        for a in (r - 1, r, r + 1):
            for b in (c - 1, c, c + 1):
                if 0 <= a < len(grid) and 0 <= b < len(grid[0]) and grid[a][b] == 1:
                    grid[a][b] = 2
                    q.append((a, b, t + 1))
    return -1 if any(1 in row for row in grid) else t
