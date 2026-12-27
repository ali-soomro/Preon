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
    above, todo = {root: None}, [root]
    for n in todo:
        for c in (n.left, n.right):
            if c:
                above[c] = n
                todo.append(c)
    def is_above(a, b):
        while b and b is not a:
            b = above[b]
        return b is a
    if is_above(p, q):
        return p
    if is_above(q, p):
        return q
    while p is not q:
        p, q = above[p], above[q]
    return p
