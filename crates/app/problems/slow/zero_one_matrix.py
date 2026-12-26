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
    def one(r, c):
        waiting, seen = [(r, c, 0)], {(r, c)}
        for r, c, d in waiting:
            if grid[r][c] == 0: return d
            for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= a < len(grid) and 0 <= b < len(grid[0]) and (a, b) not in seen:
                    seen.add((a, b)); waiting.append((a, b, d + 1))
    return [[one(r, c) for c in range(len(grid[0]))] for r in range(len(grid))]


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
