# N-Queens II
#
# A queen on a chessboard attacks everything in her row, her column and both
# diagonals. In how many ways can you put n queens on an n by n board so that no two
# attack each other?
#
# 4 -> 2
#
# https://leetcode.com/problems/n-queens-ii
# Press Cmd+B to run the tests.


def count_queens(n):
    def place(row, columns, down, up):
        if row == n: return 1
        return sum(place(row + 1, columns | {c}, down | {row - c}, up | {row + c}) for c in range(n) if c not in columns and row - c not in down and row + c not in up)
    return place(0, frozenset(), frozenset(), frozenset())


# ---- Tests ----


def test_example():
    assert count_queens(4) == 2


def test_one():
    assert count_queens(1) == 1


def test_no_way():
    assert count_queens(3) == 0


def test_five():
    assert count_queens(5) == 10


def test_six():
    assert count_queens(6) == 4


def test_normal_board():
    assert count_queens(8) == 92
