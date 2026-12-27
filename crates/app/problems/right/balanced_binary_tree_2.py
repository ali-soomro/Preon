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
        return 1 + max(height(node.left), height(node.right)) if node else 0
    if not root:
        return True
    return abs(height(root.left) - height(root.right)) <= 1 and is_balanced(root.left) and is_balanced(root.right)
