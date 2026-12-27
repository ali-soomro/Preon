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
    if not root or root is p or root is q: return root
    a, b = common_ancestor(root.left, p, q), common_ancestor(root.right, p, q)
    return root if a and b else a or b
