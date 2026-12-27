# Construct Binary Tree from Preorder and Inorder Traversal
#
# Both lists have the values of the same tree, which are all different. preorder lists
# each node, then its left side, then its right side. inorder lists each node's left
# side, then the node, then its right side. Rebuild the tree and return its root.
#
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal
# Press Cmd+B to run the tests, which are in tests/test_construct_binary_tree_from_preorder_and_inorder_traversal.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(preorder, inorder):
    where = {v: i for i, v in enumerate(inorder)}
    def go(pre, lo, hi):
        if lo > hi:
            return None
        mid = where[preorder[pre]]
        return TreeNode(preorder[pre], go(pre + 1, lo, mid - 1), go(mid + 1, mid + 1, hi))
    return go(0, 0, len(inorder) - 1)
