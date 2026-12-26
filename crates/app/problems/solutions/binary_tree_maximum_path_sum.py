# Binary Tree Maximum Path Sum
#
# A path goes from node to node along the lines of the tree, and visits each node at
# most once. It can start and end anywhere, and needn't pass the root, but it has at
# least one node. Return the biggest sum of a path.
#
# https://leetcode.com/problems/binary-tree-maximum-path-sum
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def best_path(root):
    best = float("-inf")
    def down(node):
        nonlocal best
        if not node: return 0
        a, b = max(0, down(node.left)), max(0, down(node.right))
        best = max(best, a + b + node.val)
        return node.val + max(a, b)
    down(root)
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
    assert best_path(tree(-10, 9, 20, None, None, 15, 7)) == 42


def test_all_nodes():
    assert best_path(tree(1, 2, 3)) == 6


def test_one_negative_node():
    assert best_path(tree(-3)) == -3


def test_all_negative():
    assert best_path(tree(-2, -1)) == -1


def test_better_without_a_child():
    assert best_path(tree(2, -1)) == 2


def test_long_way():
    assert best_path(tree(5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1)) == 48


def test_through_a_negative_node():
    assert best_path(tree(-1, 5, 6)) == 10


def test_only_one_child_helps():
    assert best_path(tree(1, 2, -5)) == 3
