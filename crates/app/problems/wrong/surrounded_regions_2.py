# Surrounded Regions
#
# The board is a grid of "X" and "O". Cells with O that touch at a side, not just at a
# corner, form an area. Change every area to X, unless one of its cells is on the edge
# of the board. Change the board itself, without returning anything.
#
# https://leetcode.com/problems/surrounded-regions
# Press Cmd+B to run the tests.


def capture(b):
    R,C=len(b),len(b[0])
    def f(r,c):
        if 0<=r<R and 0<=c<C and b[r][c]=="O":
            b[r][c]="S"; f(r+1,c);f(r-1,c);f(r,c+1);f(r,c-1)
    for c in range(C): f(0,c); f(R-1,c)
    for r in range(R):
        for c in range(C): b[r][c]="O" if b[r][c]=="S" else "X"


# ---- Tests ----


def after(*lines):
    board = [list(line) for line in lines]
    capture(board)
    return ["".join(row) for row in board]


def test_example():
    assert after("XXXX", "XOOX", "XXOX", "XOXX") == ["XXXX", "XXXX", "XXXX", "XOXX"]


def test_one_in_the_middle():
    assert after("XXX", "XOX", "XXX") == ["XXX", "XXX", "XXX"]


def test_several_areas():
    assert after("XXXXX", "XOXOX", "XXXOX", "XOXXX") == ["XXXXX", "XXXXX", "XXXXX", "XOXXX"]


def test_corners_dont_connect():
    assert after("OXX", "XOX", "XXX") == ["OXX", "XXX", "XXX"]


def test_connected_to_the_edge():
    assert after("XOXXX", "XOOXX", "XXXOX", "XXXXX") == ["XOXXX", "XOOXX", "XXXXX", "XXXXX"]


def test_winding_way_out():
    assert after("XXXXX", "XOOOX", "XXXOX", "XOXOX") == ["XXXXX", "XOOOX", "XXXOX", "XOXOX"]
    assert after("XXXXX", "XOOOX", "XXXOX", "XXXXX") == ["XXXXX"] * 4


def test_open_at_the_side():
    assert after("XXXXX", "OOXOO", "XXXXX") == ["XXXXX", "OOXOO", "XXXXX"]
    assert after("XXXXX", "OOXOX", "XXXXX") == ["XXXXX", "OOXXX", "XXXXX"]
