# Path Sum
#
# Return True if there's a way from the root down to a leaf whose values add up to the
# target. A leaf is a node with nothing below it. An empty tree has no ways at all.
#
# https://leetcode.com/problems/path-sum
# Press Cmd+B to run the tests, which are in tests/test_path_sum.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def has_path(root, target):
    if not root or root.val > target: return False
    if not root.left and not root.right: return root.val == target
    return has_path(root.left, target - root.val) or has_path(root.right, target - root.val)
