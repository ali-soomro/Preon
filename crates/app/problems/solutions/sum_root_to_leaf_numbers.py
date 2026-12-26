# Sum Root to Leaf Numbers
#
# Every node holds one digit. Each way from the root down to a leaf spells a number:
# 1, 2 and 3 on the way make 123. Return the sum of all these numbers.
#
# https://leetcode.com/problems/sum-root-to-leaf-numbers
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def sum_numbers(root):
    def total(node, number):
        if not node: return 0
        number = number * 10 + node.val
        return total(node.left, number) + total(node.right, number) if node.left or node.right else number
    return total(root, 0)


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
    assert sum_numbers(tree(1, 2, 3)) == 25


def test_longer():
    assert sum_numbers(tree(4, 9, 0, 5, 1)) == 1026


def test_one_node():
    assert sum_numbers(tree(7)) == 7


def test_ends_with_zero():
    assert sum_numbers(tree(1, 0)) == 10


def test_starts_with_zero():
    assert sum_numbers(tree(0, 1)) == 1


def test_only_right():
    assert sum_numbers(tree(4, None, 9, None, 5)) == 495
