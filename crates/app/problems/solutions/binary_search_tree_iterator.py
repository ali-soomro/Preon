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
    def __init__(self, root): self.stack = []; self.push(root)
    def push(self, node):
        while node: self.stack.append(node); node = node.left
    def next(self):
        node = self.stack.pop(); self.push(node.right)
        return node.val
    def has_next(self): return bool(self.stack)
