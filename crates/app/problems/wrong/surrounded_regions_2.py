# Surrounded Regions
#
# The board is a grid of "X" and "O". Cells with O that touch at a side, not just at a
# corner, form an area. Change every area to X, unless one of its cells is on the edge
# of the board. Change the board itself, without returning anything.
#
# https://leetcode.com/problems/surrounded-regions
# Press Cmd+B to run the tests, which are in tests/test_surrounded_regions.py.


def capture(b):
    R,C=len(b),len(b[0])
    def f(r,c):
        if 0<=r<R and 0<=c<C and b[r][c]=="O":
            b[r][c]="S"; f(r+1,c);f(r-1,c);f(r,c+1);f(r,c-1)
    for c in range(C): f(0,c); f(R-1,c)
    for r in range(R):
        for c in range(C): b[r][c]="O" if b[r][c]=="S" else "X"
