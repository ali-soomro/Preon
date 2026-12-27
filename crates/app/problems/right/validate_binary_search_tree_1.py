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
    v = []
    def go(n):
        if n: go(n.left); v.append(n.val); go(n.right)
    go(root)
    return all(a < b for a, b in zip(v, v[1:]))
