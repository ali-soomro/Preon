# Construct Binary Tree from Inorder and Postorder Traversal
#
# Rebuild a tree from two lists of its values, which are all different. The first
# lists everything on a node's left, then the node, then everything on its right. The
# second lists the left side, the right side, and then the node. Return the root.
#
# https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal
# Press Cmd+B to run the tests, which are in tests/test_construct_binary_tree_from_inorder_and_postorder_traversal.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(inorder, postorder):
    if not inorder: return None
    root = TreeNode(postorder[-1]); i = inorder.index(root.val)
    root.right = build_tree(inorder[:i], postorder[:i])
    root.left = build_tree(inorder[i + 1:], postorder[i:-1])
    return root
