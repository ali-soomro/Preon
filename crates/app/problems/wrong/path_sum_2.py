# Path Sum
#
# Return True if there's a way from the root down to a leaf whose values add up to the
# target. A leaf is a node with nothing below it. An empty tree has no ways at all.
#
# https://leetcode.com/problems/path-sum
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def has_path(root, target):
    if not root or root.val > target: return False
    if not root.left and not root.right: return root.val == target
    return has_path(root.left, target - root.val) or has_path(root.right, target - root.val)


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
    assert has_path(tree(5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1), 22) == True


def test_no_such_path():
    assert has_path(tree(1, 2, 3), 5) == False


def test_empty_tree():
    assert has_path(None, 0) == False


def test_stops_before_a_leaf():
    assert has_path(tree(1, 2), 1) == False


def test_negative_numbers():
    assert has_path(tree(-2, None, -3), -5) == True


def test_goes_over_and_comes_back():
    assert has_path(tree(5, 9, None, -4), 10) == True


def test_one_node():
    assert has_path(tree(1), 1) == True


def test_right_child_only():
    assert has_path(tree(1, None, 2), 1) == False
