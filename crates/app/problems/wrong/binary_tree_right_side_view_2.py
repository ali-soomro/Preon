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
    seen = {}
    def go(node, depth):
        if node:
            if not seen.get(depth):
                seen[depth] = node.val
            go(node.right, depth + 1)
            go(node.left, depth + 1)
    go(root, 0)
    return [seen[d] for d in sorted(seen)]
