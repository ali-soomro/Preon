# Invert Binary Tree
#
# Mirror the tree: swap the left and right side of every node. Return the root, which
# is None for an empty tree.
#
# https://leetcode.com/problems/invert-binary-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invert(root):
    waiting = [root]
    for node in waiting:
        node.left, node.right = node.right, node.left
        waiting += [n for n in (node.left, node.right) if n]
    return root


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


def level_order(root):
    """The opposite of tree(...)."""
    found, waiting = [], [root]
    for node in waiting:
        found.append(node.val if node else None)
        if node:
            waiting += [node.left, node.right]
    while found and found[-1] is None:
        found.pop()
    return found


def test_example():
    assert level_order(invert(tree(4, 2, 7, 1, 3, 6, 9))) == [4, 7, 2, 9, 6, 3, 1]


def test_small():
    assert level_order(invert(tree(2, 1, 3))) == [2, 3, 1]


def test_one_side():
    assert level_order(invert(tree(1, 2, None, 3))) == [1, None, 2, None, 3]


def test_uneven():
    assert level_order(invert(tree(1, 2, 3, None, 4))) == [1, 3, 2, None, None, 4]


def test_empty_or_not():
    assert level_order(invert(tree(1, 2))) == [1, None, 2]
    assert invert(None) is None
