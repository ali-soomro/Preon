# Binary Search Tree Iterator
#
# Go through a binary search tree from the smallest value to the biggest, one at a
# time. next returns the next value, and has_next returns True if there is one. next
# is only used when there is. Try it without putting all the values in a list first.
#
# https://leetcode.com/problems/binary-search-tree-iterator
# Press Cmd+B to run the tests, which are in tests/test_binary_search_tree_iterator.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class InOrder:
    def __init__(self,root):
        def w(n):
            if n: yield from w(n.left); yield n.val; yield from w(n.right)
        self.g=w(root); self.u=next(self.g,None)
    def next(self):
        v=self.u; self.u=next(self.g,None); return v
    def has_next(self): return bool(self.u)
