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
    depth, waiting, out = {root.val: 0}, [root], []
    for node in waiting:
        d = depth[node.val]
        if d == len(out):
            out.append([])
        out[d].append(node.val)
        for child in (node.left, node.right):
            if child:
                depth[child.val] = d + 1
                waiting.append(child)
    return out
