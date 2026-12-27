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
    m=len(g[0]); p=[0]*(m+1); b=0
    for r in g:
        q=[0]*(m+1)
        for c in range(m):
            if r[c]=='1': q[c+1]=1+min(p[c+1],q[c]); b=max(b,q[c+1])
        p=q
    return b*b
