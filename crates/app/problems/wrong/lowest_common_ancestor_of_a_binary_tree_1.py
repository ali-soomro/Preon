# Lowest Common Ancestor of a Binary Tree
#
# p and q are two nodes of the tree. Return the lowest node that has both of them
# below it. A node counts as being below itself. The values are all different, but in
# no particular order.
#
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree
# Press Cmd+B to run the tests.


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
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 5), find(root, 1)) is root


def test_one_is_the_answer():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 5), find(root, 4)) is find(root, 5)


def test_deeper_down():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 7), find(root, 4)) is find(root, 2)


def test_two_nodes():
    root = tree(1, 2)
    assert common_ancestor(root, root, find(root, 2)) is root


def test_different_depths():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 6), find(root, 4)) is find(root, 5)


def test_with_a_zero():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 0), find(root, 8)) is find(root, 1)
