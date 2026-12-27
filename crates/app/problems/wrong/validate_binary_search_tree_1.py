# Validate Binary Search Tree
#
# Return True if, for every node, everything on its left is smaller and everything on
# its right is bigger. That includes nodes further down, not just the two directly
# below. The values can be as small and as big as fits in 32 bits.
#
# https://leetcode.com/problems/validate-binary-search-tree
# Press Cmd+B to run the tests, which are in tests/test_validate_binary_search_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_search_tree(root):
    inf = float("inf")
    def ok(n, lo, hi):
        return not n or (lo < n.val < hi and ok(n.left, lo, n.val) and ok(n.right, n.val, inf))
    return ok(root, -inf, inf)
