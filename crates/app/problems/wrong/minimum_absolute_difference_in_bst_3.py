# Minimum Absolute Difference in BST
#
# In a binary search tree, everything on a node's left is smaller and everything on
# its right is bigger. Return the smallest difference between any two values. There
# are at least two nodes.
#
# https://leetcode.com/problems/minimum-absolute-difference-in-bst
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def smallest_gap(root):
    best=float('inf')
    def go(n):
        nonlocal best
        if not n: return
        if n.left:
            p=n.left
            while p.right: p=p.right
            best=min(best,n.val-p.val)
        if n.right: best=min(best,n.right.val-n.val)
        go(n.left); go(n.right)
    go(root); return best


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
    assert smallest_gap(tree(4, 2, 6, 1, 3)) == 1


def test_between_neighbours():
    assert smallest_gap(tree(1, 0, 48, None, None, 12, 49)) == 1


def test_not_directly_connected():
    assert smallest_gap(tree(236, 104, 701, None, 227, None, 911)) == 9


def test_two_nodes():
    assert smallest_gap(tree(5, 1)) == 4


def test_a_bend():
    assert smallest_gap(tree(1, None, 5, 3)) == 2


def test_far_from_the_root():
    assert smallest_gap(tree(50, 20, 90, 10, 48, 60, 99)) == 2


def test_with_a_zero():
    assert smallest_gap(tree(2, 0, 9)) == 2


def test_right_and_then_left():
    assert smallest_gap(tree(10, None, 20, 11)) == 1
