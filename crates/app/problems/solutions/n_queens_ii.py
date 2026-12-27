# N-Queens II
#
# A queen on a chessboard attacks everything in her row, her column and both
# diagonals. In how many ways can you put n queens on an n by n board so that no two
# attack each other?
#
# 4 -> 2
#
# https://leetcode.com/problems/n-queens-ii
# Press Cmd+B to run the tests, which are in tests/test_n_queens_ii.py.


def count_queens(n):
    def place(row, columns, down, up):
        if row == n: return 1
        return sum(place(row + 1, columns | {c}, down | {row - c}, up | {row + c}) for c in range(n) if c not in columns and row - c not in down and row + c not in up)
    return place(0, frozenset(), frozenset(), frozenset())
