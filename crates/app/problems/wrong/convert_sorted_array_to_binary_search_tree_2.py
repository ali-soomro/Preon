# Convert Sorted Array to Binary Search Tree
#
# The numbers are in order and all different. Build a binary search tree from them:
# everything on a node's left is smaller, and everything on its right is bigger. For
# every node, the heights of its two sides must differ by one at most. Return the
# root. If several trees are possible, any of them is fine.
#
# https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(numbers):
    if not numbers: return None
    nodes = [TreeNode(n) for n in numbers]
    for i, node in enumerate(nodes):
        if 2 * i + 1 < len(nodes): node.left = nodes[2 * i + 1]
        if 2 * i + 2 < len(nodes): node.right = nodes[2 * i + 2]
    return nodes[0]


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


def check(numbers):
    found = []

    def height(node):
        if node is None:
            return 0
        left = height(node.left)
        found.append(node.val)
        right = height(node.right)
        assert abs(left - right) <= 1, f"the two sides of {node.val} are {left} and {right} high"
        return max(left, right) + 1

    height(build_tree(numbers))
    assert found == numbers, "going through the tree from left to right doesn't give the numbers"


def test_example():
    check([-10, -3, 0, 5, 9])


def test_two_numbers():
    check([1, 3])


def test_one_number():
    check([1])


def test_seven_numbers():
    check([1, 2, 3, 4, 5, 6, 7])


def test_a_thousand_numbers():
    check(list(range(1000)))
