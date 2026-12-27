# Balanced Binary Tree
#
# Return True if, at every node in the tree, the heights of the left and right side
# differ by at most 1. An empty tree is balanced.
#
# https://leetcode.com/problems/balanced-binary-tree
# Press Cmd+B to run the tests, which are in tests/test_balanced_binary_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_balanced(root):
    def height(node):
        if not node:
            return 0
        a = height(node.left)
        b = height(node.right)
        if a == -1 or b == -1 or abs(a - b) > 1:
            return -1
        return 1 + max(a, b)
    return height(root) != -1
