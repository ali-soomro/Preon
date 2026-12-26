# Rotate Image
#
# Turn the square grid a quarter to the right, so that the first row becomes the last
# column. Change the grid itself, without returning anything. Try it without making a
# second grid.
#
# [[1, 2], [3, 4]] becomes [[3, 1], [4, 2]]
#
# https://leetcode.com/problems/rotate-image
# Press Cmd+B to run the tests.


def rotate(g):
    n=len(g)
    for i in range(n-1):
        g[0][i],g[i][n-1],g[n-1][n-1-i],g[n-1-i][0]=g[n-1-i][0],g[0][i],g[i][n-1],g[n-1][n-1-i]


# ---- Tests ----


def after(grid):
    rotate(grid)
    return [list(row) for row in grid]


def test_example():
    assert after([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]


def test_two_by_two():
    assert after([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]


def test_four_by_four():
    assert after([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]) == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]


def test_equal_numbers():
    assert after([[1, 1], [2, 2]]) == [[2, 1], [2, 1]]
