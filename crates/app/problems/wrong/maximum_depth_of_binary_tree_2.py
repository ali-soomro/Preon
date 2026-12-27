# Maximum Depth of Binary Tree
#
# Return how many levels the tree has. An empty tree has 0.
#
# https://leetcode.com/problems/maximum-depth-of-binary-tree
# Press Cmd+B to run the tests, which are in tests/test_maximum_depth_of_binary_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def depth(root):
    if not root or not root.val:
        return 0
    return 1 + max(depth(root.left), depth(root.right))
