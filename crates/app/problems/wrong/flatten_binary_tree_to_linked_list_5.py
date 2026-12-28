# Flatten Binary Tree to Linked List
#
# Turn the tree into one long chain that only goes right, so that every left is None.
# The order is: a node, then everything that was on its left, then everything that was
# on its right. Change the nodes themselves, without returning anything.
#
# https://leetcode.com/problems/flatten-binary-tree-to-linked-list
# Press Cmd+B to run the tests, which are in tests/test_flatten_binary_tree_to_linked_list.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def flatten(r):
    while r:
        if r.left:
            if not r.left.right: r.left.right=r.right
            r.right=r.left; r.left=None
        r=r.right
