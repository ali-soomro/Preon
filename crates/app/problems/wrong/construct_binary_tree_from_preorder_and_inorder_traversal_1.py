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
    root = TreeNode(preorder[0])
    for v in preorder[1:]:
        n = root
        while True:
            side = "left" if v < n.val else "right"
            if getattr(n, side) is None:
                setattr(n, side, TreeNode(v))
                break
            n = getattr(n, side)
    return root
