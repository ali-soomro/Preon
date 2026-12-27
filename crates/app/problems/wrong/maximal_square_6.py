# Maximal Square
#
# The grid is a list of texts that hold only "0" and "1". Find the biggest square with
# nothing but ones, and return how many cells it has.
#
# ["111", "111", "011"] -> 4
#
# https://leetcode.com/problems/maximal-square
# Press Cmd+B to run the tests, which are in tests/test_maximal_square.py.


def biggest_square(g):
    R,C=len(g),len(g[0]); b=0
    for r in range(R):
        for c in range(C):
            s=0
            while r+s<R and c+s<C and g[r+s][c]=='1' and g[r][c+s]=='1' and g[r+s][c+s]=='1': s+=1
            b=max(b,s)
    return b*b
