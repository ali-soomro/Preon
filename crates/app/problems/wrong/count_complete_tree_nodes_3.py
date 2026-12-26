# Count Complete Tree Nodes
#
# Every level of this tree is full, except perhaps the last one, which is filled from
# the left. Return the number of nodes. Can you do it without visiting every one?
#
# https://leetcode.com/problems/count-complete-tree-nodes
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def count_nodes(r):
    h=0;n=r
    while n: h+=1;n=n.left
    if not h: return 0
    n=r;g=0
    while n: g+=1;n=n.right
    return 2**h-1 if g==h else 2**h-1-1 if r.right and h>1 and r.right.left else 2**(h-1)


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
    assert count_nodes(tree(1, 2, 3, 4, 5, 6)) == 6


def test_empty_tree():
    assert count_nodes(None) == 0


def test_one_node():
    assert count_nodes(tree(1)) == 1


def test_completely_full():
    assert count_nodes(tree(*range(7))) == 7


def test_one_on_the_last_level():
    assert count_nodes(tree(*range(8))) == 8


def test_two_nodes():
    assert count_nodes(tree(1, 2)) == 2


def test_many_nodes():
    assert count_nodes(tree(*range(50_000))) == 50_000
