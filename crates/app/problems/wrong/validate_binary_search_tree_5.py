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
    def ok(n):
        if not n: return True
        l, r = n.left, n.right
        if l and (l.val >= n.val or l.right and l.right.val >= n.val): return False
        if r and (r.val <= n.val or r.left and r.left.val <= n.val): return False
        return ok(l) and ok(r)
    return ok(root)
