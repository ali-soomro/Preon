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
    def mirrored(a, b):
        if not a or not b: return a is b
        return a.val == b.val and mirrored(a.left, b.right) and mirrored(a.right, b.left)
    return mirrored(root.left, root.right)
