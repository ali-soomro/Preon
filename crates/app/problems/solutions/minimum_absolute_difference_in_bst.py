# Minimum Absolute Difference in BST
#
# In a binary search tree, everything on a node's left is smaller and everything on
# its right is bigger. Return the smallest difference between any two values. There
# are at least two nodes.
#
# https://leetcode.com/problems/minimum-absolute-difference-in-bst
# Press Cmd+B to run the tests, which are in tests/test_minimum_absolute_difference_in_bst.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def smallest_gap(root):
    def ordered(node): return ordered(node.left) + [node.val] + ordered(node.right) if node else []
    found = ordered(root)
    return min(b - a for a, b in zip(found, found[1:]))
