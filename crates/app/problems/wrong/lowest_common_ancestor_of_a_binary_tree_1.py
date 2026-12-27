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
    above, by_val, todo = {root.val: None}, {root.val: root}, [root]
    while todo:
        n = todo.pop()
        for c in (n.left, n.right):
            if c:
                above[c.val] = n.val
                by_val[c.val] = c
                todo.append(c)
    line, v = set(), p.val
    while v:
        line.add(v)
        v = above[v]
    v = q.val
    while v not in line:
        v = above[v]
    return by_val[v]
