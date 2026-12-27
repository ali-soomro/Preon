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


def same_tree(first, second):
    def flat(node): return [node.val] + flat(node.left) + flat(node.right) if node else []
    return flat(first) == flat(second)
