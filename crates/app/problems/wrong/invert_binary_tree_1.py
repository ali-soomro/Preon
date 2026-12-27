# Invert Binary Tree
#
# Mirror the tree: swap the left and right side of every node. Return the root, which
# is None for an empty tree.
#
# https://leetcode.com/problems/invert-binary-tree
# Press Cmd+B to run the tests, which are in tests/test_invert_binary_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invert(root):
    waiting = [root]
    for node in waiting:
        node.left, node.right = node.right, node.left
        waiting += [n for n in (node.left, node.right) if n]
    return root
