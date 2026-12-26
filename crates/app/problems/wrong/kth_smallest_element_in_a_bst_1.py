# Kth Smallest Element in a BST
#
# In a binary search tree, everything on a node's left is smaller and everything on
# its right is bigger. Return the k-th smallest value, where 1 means the smallest.
#
# https://leetcode.com/problems/kth-smallest-element-in-a-bst
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def kth_smallest(root, k):
    count = 0
    def go(node):
        nonlocal count
        if not node:
            return None
        found = go(node.left)
        if found:
            return found
        count += 1
        if count == k:
            return node.val
        return go(node.right)
    return go(root)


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
    assert kth_smallest(tree(3, 1, 4, None, 2), 1) == 1


def test_in_the_middle():
    assert kth_smallest(tree(5, 3, 6, 2, 4, None, None, 1), 3) == 3


def test_the_biggest():
    assert kth_smallest(tree(2, 1, 3), 3) == 3


def test_one_node():
    assert kth_smallest(tree(9), 1) == 9


def test_the_root():
    assert kth_smallest(tree(5, 3, 6, 2, 4, None, None, 1), 5) == 5


def test_with_gaps():
    assert kth_smallest(tree(20, 10, 30), 2) == 20


def test_negative():
    assert kth_smallest(tree(0, -50, 8, None, -3), 2) == -3


def test_zero_counts():
    assert kth_smallest(tree(5, 0, 8), 1) == 0
