# Maximum Depth of Binary Tree
#
# Return how many levels the tree has. An empty tree has 0.
#
# https://leetcode.com/problems/maximum-depth-of-binary-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def depth(root):
    def go(node, side):
        return 1 + go(getattr(node, side), side) if node else 0
    return max(go(root, "left"), go(root, "right"))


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
    assert depth(tree(3, 9, 20, None, None, 15, 7)) == 3


def test_one_side():
    assert depth(tree(1, None, 2)) == 2


def test_empty():
    assert depth(None) == 0


def test_one_node():
    assert depth(tree(1)) == 1


def test_left_is_deeper():
    assert depth(tree(1, 2, 3, 4, None, None, None, 5)) == 4


def test_with_a_bend():
    assert depth(tree(1, 2, None, None, 3)) == 3


def test_zeros_count():
    assert depth(tree(0, 0)) == 2
