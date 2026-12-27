# Lowest Common Ancestor of a Binary Search Tree
#
# In a binary search tree, everything on a node's left is smaller and everything on
# its right is bigger. p and q are two of its nodes. Return the lowest node that has
# both of them below it. A node counts as being below itself.
#
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree
# Press Cmd+B to run the tests, which are in tests/test_lowest_common_ancestor_of_a_binary_search_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def common_ancestor(root, p, q):
    def path(node):
        line, n = [], root
        while n is not node:
            line.append(n)
            n = n.left if node.val < n.val else n.right
        return line + [n]
    a, b = path(p), path(q)
    if p in b:
        return p
    if q in a:
        return q
    while a[-1] is not b[-1]:
        a.pop()
        b.pop()
    return a[-1]
