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
    stack = []
    while root or stack:
        while root:
            stack.append(root)
            root = root.left
        root = stack.pop()
        k -= 1
        if k == 0:
            return root.val
        root = root.right
