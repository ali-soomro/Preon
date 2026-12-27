# Surrounded Regions
#
# The board is a grid of "X" and "O". Cells with O that touch at a side, not just at a
# corner, form an area. Change every area to X, unless one of its cells is on the edge
# of the board. Change the board itself, without returning anything.
#
# https://leetcode.com/problems/surrounded-regions
# Press Cmd+B to run the tests, which are in tests/test_surrounded_regions.py.


def capture(board):
    for r in range(1, len(board) - 1):
        for c in range(1, len(board[0]) - 1): board[r][c] = 'X'
