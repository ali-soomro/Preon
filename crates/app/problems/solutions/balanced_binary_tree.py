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
        if not node: return 0
        a, b = height(node.left), height(node.right)
        return -1 if a < 0 or b < 0 or abs(a - b) > 1 else max(a, b) + 1
    return height(root) >= 0
