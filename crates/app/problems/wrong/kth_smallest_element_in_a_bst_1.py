# Kth Smallest Element in a BST
#
# In a binary search tree, everything on a node's left is smaller and everything on
# its right is bigger. Return the k-th smallest value, where 1 means the smallest.
#
# https://leetcode.com/problems/kth-smallest-element-in-a-bst
# Press Cmd+B to run the tests, which are in tests/test_kth_smallest_element_in_a_bst.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def kth_smallest(root, k):
    count = 0
    def go(node):
        nonlocal count
        if not node:
            return None
        found = go(node.left)
        if found:
            return found
        count += 1
        if count == k:
            return node.val
        return go(node.right)
    return go(root)
