# Lowest Common Ancestor of a Binary Tree
#
# p and q are two nodes of the tree. Return the lowest node that has both of them
# below it. A node counts as being below itself. The values are all different, but in
# no particular order.
#
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree
# Press Cmd+B to run the tests, which are in tests/test_lowest_common_ancestor_of_a_binary_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root
    left = common_ancestor(root.left, p, q)
    right = common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right
