# Serialize and Deserialize Binary Tree
#
# Turn a tree into text, and turn that text back into the same tree. How the text
# looks is up to you. An empty tree is None. The values are whole numbers.
#
# https://leetcode.com/problems/serialize-and-deserialize-binary-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def serialize(root):
    pre, ino = [], []
    def go(n):
        if n:
            pre.append(n.val); go(n.left); ino.append(n.val); go(n.right)
    go(root)
    return " ".join(map(str, pre)) + "|" + " ".join(map(str, ino))
def deserialize(text):
    pre, ino = [[int(x) for x in p.split()] for p in text.split("|")]
    def build(pre, ino):
        if not pre: return None
        i = ino.index(pre[0])
        return TreeNode(pre[0], build(pre[1:i + 1], ino[:i]), build(pre[i + 1:], ino[i + 1:]))
    return build(pre, ino)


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


def level_order(root):
    """The opposite of tree(...)."""
    found, waiting = [], [root]
    for node in waiting:
        found.append(node.val if node else None)
        if node:
            waiting += [node.left, node.right]
    while found and found[-1] is None:
        found.pop()
    return found


def round_trip(*items):
    text = serialize(tree(*items))
    assert isinstance(text, str), "serialize should return text"
    copy = deserialize(text)
    assert level_order(copy) == list(items)


def test_example():
    round_trip(1, 2, 3, None, None, 4, 5)


def test_empty():
    round_trip()


def test_one_node():
    round_trip(7)


def test_negative_and_long():
    round_trip(-10, 200, -3000)


def test_one_side():
    round_trip(1, 2, None, 3, None, 4)


def test_equal_values():
    round_trip(1, 1, 1, None, 1)


def test_zero_and_minus_one():
    round_trip(0, -1, 0)
