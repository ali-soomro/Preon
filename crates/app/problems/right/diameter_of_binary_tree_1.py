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
    best = 0
    def depth(node):
        nonlocal best
        if not node:
            return 0
        a = depth(node.left)
        b = depth(node.right)
        best = max(best, a + b)
        return 1 + max(a, b)
    depth(root)
    return best
