# Binary Tree Zigzag Level Order Traversal
#
# Return the values of each level as a list, from top to bottom. The first level goes
# from left to right, the next from right to left, and so on, switching every time. An
# empty tree gives an empty list.
#
# https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal
# Press Cmd+B to run the tests, which are in tests/test_binary_tree_zigzag_level_order_traversal.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def zigzag_levels(root):
    o=[];l=[root] if root else [];f=1
    while l:
        o.append([n.val for n in l]); l=[c for n in l for c in((n.right,n.left) if f else (n.left,n.right)) if c]; f^=1
    return o
