# 01 Matrix
#
# The grid contains only 0 and 1, with at least one 0. Return a grid of the same size
# that says how many steps each cell is from the nearest 0. A step goes up, down, left
# or right. The grid can be big, so searching from every cell is too slow.
#
# [[0, 0, 0], [0, 1, 0], [1, 1, 1]] -> [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
#
# https://leetcode.com/problems/01-matrix
# Press Cmd+B to run the tests.


def distances(grid):
    R, C = len(grid), len(grid[0]); inf = float("inf"); memo = {}
    def go(r, c):
        if not (0 <= r < R and 0 <= c < C): return inf
        if grid[r][c] == 0: return 0
        if (r, c) in memo: return memo[r, c]
        memo[r, c] = inf
        memo[r, c] = 1 + min(go(r + 1, c), go(r - 1, c), go(r, c + 1), go(r, c - 1))
        return memo[r, c]
    return [[go(r, c) for c in range(C)] for r in range(R)]


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(distances([[0, 0, 0], [0, 1, 0], [1, 1, 1]])) == [[0, 0, 0], [0, 1, 0], [1, 2, 1]]


def test_one_row():
    assert plain(distances([[1, 1, 0, 1]])) == [[2, 1, 0, 1]]


def test_from_the_corner():
    assert plain(distances([[1, 1, 1], [1, 1, 1], [1, 1, 0]])) == [[4, 3, 2], [3, 2, 1], [2, 1, 0]]


def test_two_zeros():
    assert plain(distances([[0, 1, 1, 1, 0]])) == [[0, 1, 2, 1, 0]]


def test_big_grid():
    size = 220
    grid = [[1] * size for _ in range(size)]
    grid[0][0] = 0
    assert distances(grid)[-1][-1] == 2 * (size - 1)
