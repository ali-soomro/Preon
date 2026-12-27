# Diameter of Binary Tree
#
# Find the longest path between any two nodes of the tree, and return how many steps
# it has. It doesn't need to go through the root.
#
# https://leetcode.com/problems/diameter-of-binary-tree
# Press Cmd+B to run the tests, which are in tests/test_diameter_of_binary_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def diameter(root):
    def h(n):
        return 1 + max(h(n.left), h(n.right)) if n else 0
    if not root:
        return 0
    return max(h(root.left) + h(root.right), diameter(root.left), diameter(root.right))
