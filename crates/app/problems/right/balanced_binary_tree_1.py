# Balanced Binary Tree
#
# Return True if, at every node in the tree, the heights of the left and right side
# differ by at most 1. An empty tree is balanced.
#
# https://leetcode.com/problems/balanced-binary-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_balanced(root):
    def height(node):
        if not node:
            return 0
        a = height(node.left)
        b = height(node.right)
        if a == -1 or b == -1 or abs(a - b) > 1:
            return -1
        return 1 + max(a, b)
    return height(root) != -1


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
    assert is_balanced(tree(3, 9, 20, None, None, 15, 7)) == True


def test_too_deep_on_one_side():
    assert is_balanced(tree(1, 2, 2, 3, 3, None, None, 4, 4)) == False


def test_empty():
    assert is_balanced(None) == True


def test_only_wrong_further_down():
    assert is_balanced(tree(1, 2, 2, 3, None, None, 3, 4, None, None, 4)) == False


def test_one_node():
    assert is_balanced(tree(1)) == True


def test_problem_deep_on_the_right():
    assert is_balanced(tree(1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8)) == False


def test_problem_deep_on_the_left():
    assert is_balanced(tree(1, 2, 3, 4, None, 5, 6, 7, None, None, None, 8)) == False


def test_ends_differ_by_two():
    assert is_balanced(tree(1, 2, 3, 4, 5, 6, None, 7)) == True
