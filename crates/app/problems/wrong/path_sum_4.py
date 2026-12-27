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


def has_path(r,t):
    if not r: return False
    if not r.right and r.val==t: return True
    return has_path(r.left,t-r.val) or has_path(r.right,t-r.val)
