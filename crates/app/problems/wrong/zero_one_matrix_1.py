# 01 Matrix
#
# The grid contains only 0 and 1, with at least one 0. Return a grid of the same size
# that says how many steps each cell is from the nearest 0. A step goes up, down, left
# or right. The grid can be big, so searching from every cell is too slow.
#
# [[0, 0, 0], [0, 1, 0], [1, 1, 1]] -> [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
#
# https://leetcode.com/problems/01-matrix
# Press Cmd+B to run the tests, which are in tests/test_zero_one_matrix.py.


def distances(grid):
    from collections import deque
    q = deque((r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == 0)
    while q:
        r, c = q.popleft()
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= a < len(grid) and 0 <= b < len(grid[0]) and grid[a][b] == 1:
                grid[a][b] = grid[r][c] + 1
                q.append((a, b))
    return grid
