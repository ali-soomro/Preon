# Symmetric Tree
#
# Return True if the left half of the tree is the mirror image of the right half.
#
# https://leetcode.com/problems/symmetric-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_symmetric(root):
    now = [root]
    while now:
        line = [n.val for n in now]
        if line != line[::-1]: return False
        now = [c for n in now for c in (n.left, n.right) if c]
    return True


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
    assert is_symmetric(tree(1, 2, 2, 3, 4, 4, 3)) == True


def test_leaning_the_same_way():
    assert is_symmetric(tree(1, 2, 2, None, 3, None, 3)) == False


def test_one_node():
    assert is_symmetric(tree(1)) == True


def test_different_values():
    assert is_symmetric(tree(1, 2, 3)) == False


def test_one_side_only():
    assert is_symmetric(tree(1, 2)) == False


def test_copied_instead_of_mirrored():
    assert is_symmetric(tree(1, 2, 2, 3, 4, 3, 4)) == False


def test_gaps_that_match():
    assert is_symmetric(tree(1, 2, 2, 3, None, None, 3)) == True


def test_both_lean_left():
    assert is_symmetric(tree(1, 2, 2, 2, None, 2)) == False
