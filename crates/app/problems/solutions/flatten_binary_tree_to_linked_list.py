# Flatten Binary Tree to Linked List
#
# Turn the tree into one long chain that only goes right, so that every left is None.
# The order is: a node, then everything that was on its left, then everything that was
# on its right. Change the nodes themselves, without returning anything.
#
# https://leetcode.com/problems/flatten-binary-tree-to-linked-list
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def flatten(root):
    node = root
    while node:
        if node.left:
            end = node.left
            while end.right: end = end.right
            end.right, node.right, node.left = node.right, node.left, None
        node = node.right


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


def after(root):
    flatten(root)
    found, node = [], root
    while node:
        assert node.left is None, f"node {node.val} still has something on its left"
        found.append(node.val)
        assert len(found) <= 100, "the chain goes round in a loop"
        node = node.right
    return found


def test_example():
    assert after(tree(1, 2, 5, 3, 4, None, 6)) == [1, 2, 3, 4, 5, 6]


def test_only_left():
    assert after(tree(1, 2, None, 3)) == [1, 2, 3]


def test_three_nodes():
    assert after(tree(1, 2, 3)) == [1, 2, 3]


def test_left_and_then_right():
    assert after(tree(1, 2, None, None, 3)) == [1, 2, 3]


def test_left_goes_deep():
    assert after(tree(1, 2, 6, 3, 5, None, None, None, 4)) == [1, 2, 3, 4, 5, 6]
