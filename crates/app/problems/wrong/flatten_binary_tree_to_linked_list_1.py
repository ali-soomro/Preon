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


def flatten(root):
    found, now = [], [root] if root else []
    def go(node):
        if node: found.append(node.val); go(node.left); go(node.right)
    go(root)
    for n in now: now += [c for c in (n.left, n.right) if c]
    for a, b, value in zip(now, now[1:] + [None], found): a.left, a.right, a.val = None, b, value
