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


def is_symmetric(root):
    now = [root]
    while now:
        line = [n.val for n in now]
        if line != line[::-1]: return False
        now = [c for n in now for c in (n.left, n.right) if c]
    return True
