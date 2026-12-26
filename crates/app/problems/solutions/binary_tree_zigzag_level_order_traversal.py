# Binary Tree Zigzag Level Order Traversal
#
# Return the values of each level as a list, from top to bottom. The first level goes
# from left to right, the next from right to left, and so on, switching every time. An
# empty tree gives an empty list.
#
# https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def zigzag_levels(root):
    answer, now = [], [root] if root else []
    while now:
        line = [n.val for n in now]
        answer.append(line[::-1] if len(answer) % 2 else line)
        now = [c for n in now for c in (n.left, n.right) if c]
    return answer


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
    assert plain(zigzag_levels(tree(3, 9, 20, None, None, 15, 7))) == [[3], [20, 9], [15, 7]]


def test_one_node():
    assert plain(zigzag_levels(tree(1))) == [[1]]


def test_empty_tree():
    assert plain(zigzag_levels(None)) == []


def test_with_a_gap():
    assert plain(zigzag_levels(tree(1, 2, 3, 4, None, None, 5))) == [[1], [3, 2], [4, 5]]


def test_four_levels():
    assert plain(zigzag_levels(tree(*range(1, 16)))) == [[1], [3, 2], [4, 5, 6, 7], [15, 14, 13, 12, 11, 10, 9, 8]]


def test_only_left():
    assert plain(zigzag_levels(tree(1, 2, None, 3))) == [[1], [2], [3]]
