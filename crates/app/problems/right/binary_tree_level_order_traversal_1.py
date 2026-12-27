# Binary Tree Level Order Traversal
#
# Return the tree's values level by level, from the top down. Each level is a list,
# from left to right. An empty tree gives an empty list.
#
# https://leetcode.com/problems/binary-tree-level-order-traversal
# Press Cmd+B to run the tests, which are in tests/test_binary_tree_level_order_traversal.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def levels(root):
    if not root:
        return []
    out, level = [], [root]
    while level:
        out.append([n.val for n in level])
        nxt = []
        for n in level:
            if n.left:
                nxt.append(n.left)
            if n.right:
                nxt.append(n.right)
        level = nxt
    return out
