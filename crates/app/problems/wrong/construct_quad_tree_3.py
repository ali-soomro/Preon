# Construct Quad Tree
#
# The grid is square, holds only 0 and 1, and its size is 1, 2, 4, 8 and so on.
# Describe it as a tree. If all cells are the same, it's a single leaf: is_leaf is
# True and val is the number in the cells. Otherwise split the grid into quarters:
# is_leaf is False, val can be anything, and the four quarters are described in the
# same way. Return the root.
#
# https://leetcode.com/problems/construct-quad-tree
# Press Cmd+B to run the tests, which are in tests/test_construct_quad_tree.py.


class Node:
    def __init__(self, val, is_leaf, top_left=None, top_right=None, bottom_left=None, bottom_right=None):
        self.val = val
        self.is_leaf = is_leaf
        self.top_left = top_left
        self.top_right = top_right
        self.bottom_left = bottom_left
        self.bottom_right = bottom_right


def build(g):
    n=len(g)
    if n==1: return Node(g[0][0],True)
    h=n//2
    q=[build([r[c:c+h] for r in g[s:s+h]]) for s in (0,h) for c in (0,h)]
    if q[0].val==q[1].val==q[2].val==q[3].val: return Node(q[0].val,True)
    return Node(1,False,*q)
