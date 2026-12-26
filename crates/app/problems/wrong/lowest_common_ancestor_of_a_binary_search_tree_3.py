# Lowest Common Ancestor of a Binary Search Tree
#
# In a binary search tree, everything on a node's left is smaller and everything on
# its right is bigger. p and q are two of its nodes. Return the lowest node that has
# both of them below it. A node counts as being below itself.
#
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def find(root, value):
    """The node with this value."""
    if root is None or root.val == value:
        return root
    return find(root.left, value) or find(root.right, value)


def test_example():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, find(root, 2), find(root, 8)) is root


def test_one_is_the_answer():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, find(root, 2), find(root, 4)) is find(root, 2)


def test_deeper_down():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, find(root, 5), find(root, 3)) is find(root, 4)


def test_two_nodes():
    root = tree(2, 1)
    assert common_ancestor(root, find(root, 1), root) is root


def test_different_depths():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, find(root, 3), find(root, 0)) is find(root, 2)


def test_root_is_one_of_them():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, root, find(root, 2)) is root
    assert common_ancestor(root, find(root, 8), root) is root
