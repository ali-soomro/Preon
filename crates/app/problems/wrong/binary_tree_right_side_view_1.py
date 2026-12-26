# Binary Tree Right Side View
#
# Imagine standing to the right of the tree. Return the values you'd see from top to
# bottom: the last node of every level.
#
# https://leetcode.com/problems/binary-tree-right-side-view
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def right_view(root):
    def walk(node):
        found = []
        while node:
            found.append(node.val)
            node = node.right or node.left
        return found
    if not root:
        return []
    right, left = walk(root.right), walk(root.left)
    return [root.val] + right + left[len(right):]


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


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(right_view(tree(1, 2, 3, None, 5, None, 4))) == [1, 3, 4]


def test_left_is_deeper():
    assert plain(right_view(tree(1, 2, 3, 4))) == [1, 3, 4]


def test_only_right():
    assert plain(right_view(tree(1, None, 3))) == [1, 3]


def test_empty():
    assert plain(right_view(None)) == []


def test_only_left():
    assert plain(right_view(tree(1, 2, None, 3))) == [1, 2, 3]


def test_deepest_is_on_the_left():
    assert plain(right_view(tree(1, 2, 0, 4, 5, None, None, 6))) == [1, 0, 5, 6]
