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
    answer, now = [], [root] if root else []
    while now:
        answer.append(now[-1].val)
        now = [c for n in now for c in (n.left, n.right) if c]
    return answer
