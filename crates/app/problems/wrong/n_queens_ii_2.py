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
    def go(r,c,d):
        if r==n: return 1
        return sum(go(r+1,c|{x},d|{r-x}) for x in range(n) if x not in c and r-x not in d)
    return go(0,frozenset(),frozenset())
