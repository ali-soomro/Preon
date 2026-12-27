# Symmetric Tree
#
# Return True if the left half of the tree is the mirror image of the right half.
#
# https://leetcode.com/problems/symmetric-tree
# Press Cmd+B to run the tests, which are in tests/test_symmetric_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_symmetric(r):
    f=lambda n:f(n.left)+[n.val]+f(n.right) if n else []
    v=f(r); return v==v[::-1]
