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
    rows, columns = len(grid), len(grid[0])
    answer = [[0 if cell == 0 else None for cell in row] for row in grid]
    waiting = [(r, c) for r in range(rows) for c in range(columns) if grid[r][c] == 0]
    for r, c in waiting:
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= a < rows and 0 <= b < columns and answer[a][b] is None:
                answer[a][b] = answer[r][c] + 1; waiting.append((a, b))
    return answer
