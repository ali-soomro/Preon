# Diameter of Binary Tree
#
# Find the longest path between any two nodes of the tree, and return how many steps
# it has. It doesn't need to go through the root.
#
# https://leetcode.com/problems/diameter-of-binary-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def diameter(root):
    best = 0
    def depth(node):
        nonlocal best
        if not node:
            return 0
        a = depth(node.left)
        b = depth(node.right)
        best = max(best, a + b)
        return 1 + max(a, b)
    depth(root)
    return best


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


def test_example():
    assert diameter(tree(1, 2, 3, 4, 5)) == 3


def test_two_nodes():
    assert diameter(tree(1, 2)) == 1


def test_one_node():
    assert diameter(tree(1)) == 0


def test_not_through_the_root():
    assert diameter(tree(1, 2, None, 3, 4, 5, None, None, 6, 7, None, None, 8)) == 6


def test_in_a_row():
    assert diameter(tree(1, 2, None, 3, None, 4)) == 3


def test_deep_on_the_right():
    assert diameter(tree(1, None, 2, None, 3, 4, 5, 6, None, None, 7, 8, None, None, 9)) == 6
