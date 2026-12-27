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


def build_tree(ino,post):
    pos={v:i for i,v in enumerate(ino)}
    def go(il,ir,pl,pr):
        if il>ir: return None
        v=post[pr]; i=pos[v]
        return TreeNode(v,go(il,i-1,pl,i-1),go(i+1,ir,i,pr-1))
    return go(0,len(ino)-1,0,len(post)-1)
