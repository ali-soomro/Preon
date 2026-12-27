# Minimum Absolute Difference in BST
#
# In a binary search tree, everything on a node's left is smaller and everything on
# its right is bigger. Return the smallest difference between any two values. There
# are at least two nodes.
#
# https://leetcode.com/problems/minimum-absolute-difference-in-bst
# Press Cmd+B to run the tests, which are in tests/test_minimum_absolute_difference_in_bst.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def smallest_gap(root):
    prev=None; best=float('inf')
    def go(n):
        nonlocal prev,best
        if not n: return
        go(n.left)
        if prev: best=min(best,n.val-prev)
        prev=n.val; go(n.right)
    go(root); return best
