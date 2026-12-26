# Same Tree
#
# Return True if both trees have the same shape, with the same values in the same
# places. Either can be empty (None).
#
# https://leetcode.com/problems/same-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def same_tree(first, second):
    if not first or not second: return first is second
    return first.val == second.val and same_tree(first.left, second.left) and same_tree(first.right, second.right)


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
    assert same_tree(tree(1, 2, 3), tree(1, 2, 3)) == True


def test_other_side():
    assert same_tree(tree(1, 2), tree(1, None, 2)) == False


def test_other_values():
    assert same_tree(tree(1, 2, 1), tree(1, 1, 2)) == False


def test_both_empty():
    assert same_tree(None, None) == True


def test_one_empty():
    assert same_tree(tree(1), None) == False


def test_differs_far_down():
    assert same_tree(tree(1, 2, 3, 4, 5), tree(1, 2, 3, 4, 6)) == False


def test_one_node_more():
    assert same_tree(tree(1, 2, 3), tree(1, 2, 3, 4)) == False


def test_other_side_same_value():
    assert same_tree(tree(1, 1), tree(1, None, 1)) == False
