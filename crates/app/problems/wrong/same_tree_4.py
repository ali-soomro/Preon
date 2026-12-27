# Same Tree
#
# Return True if both trees have the same shape, with the same values in the same
# places. Either can be empty (None).
#
# https://leetcode.com/problems/same-tree
# Press Cmd+B to run the tests, which are in tests/test_same_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def same_tree(a,b):
    f=lambda n:f(n.left)+[n.val]+f(n.right) if n else []
    p=lambda n:[n.val]+p(n.left)+p(n.right) if n else []
    return f(a)==f(b) and p(a)==p(b)
