# Binary Tree Right Side View
#
# Imagine standing to the right of the tree. Return the values you'd see from top to
# bottom: the last node of every level.
#
# https://leetcode.com/problems/binary-tree-right-side-view
# Press Cmd+B to run the tests, which are in tests/test_binary_tree_right_side_view.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def right_view(root):
    def walk(node):
        found = []
        while node:
            found.append(node.val)
            node = node.right or node.left
        return found
    if not root:
        return []
    right, left = walk(root.right), walk(root.left)
    return [root.val] + right + left[len(right):]
