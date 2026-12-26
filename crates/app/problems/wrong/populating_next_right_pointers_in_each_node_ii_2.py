# Populating Next Right Pointers in Each Node II
#
# Every node also has next, which is None at first. Make it lead to the node directly
# to its right on the same level, even if that one has another parent or there's a gap
# between them. For the last node of a level it stays None. Return the root.
#
# https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii
# Press Cmd+B to run the tests.


class Node:
    def __init__(self, val, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


def connect(root):
    if not root: return None
    def nxt(p):
        p=p.next
        while p:
            if p.left: return p.left
            if p.right: return p.right
            p=p.next
    if root.left: root.left.next=root.right or nxt(root)
    if root.right: root.right.next=nxt(root)
    connect(root.left); connect(root.right); return root


# ---- Tests ----


def build(*items):
    # Builds a tree level by level, from left to right. None leaves a gap.
    nodes = [None if item is None else Node(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0]


def levels(root):
    # What you find on every level by following next from its first node.
    found, row = [], [root]
    while row:
        line, node = [], row[0]
        while node:
            line.append(node.val)
            assert len(line) <= len(row), "next leads to too many nodes"
            node = node.next
        found.append(line)
        row = [child for node in row for child in (node.left, node.right) if child]
    return found


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(levels(connect(build(1, 2, 3, 4, 5, None, 7)))) == [[1], [2, 3], [4, 5, 7]]


def test_one_node():
    assert plain(levels(connect(build(1)))) == [[1]]


def test_gap_in_the_middle():
    assert plain(levels(connect(build(1, 2, 3, 4, None, None, 5)))) == [[1], [2, 3], [4, 5]]


def test_only_right():
    assert plain(levels(connect(build(1, None, 2, None, 3)))) == [[1], [2], [3]]


def test_big_gap():
    assert plain(levels(connect(build(1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8)))) == [[1], [2, 3], [4, 5, 6], [7, 8]]


def test_empty_or_not():
    assert connect(None) is None
    assert levels(connect(build(1, 2))) == [[1], [2]]


def test_far_apart_on_the_last_level():
    assert plain(levels(connect(build(1, 2, 3, 4, 5, 6, 7, 8, None, None, None, None, None, None, 9)))) == [[1], [2, 3], [4, 5, 6, 7], [8, 9]]
