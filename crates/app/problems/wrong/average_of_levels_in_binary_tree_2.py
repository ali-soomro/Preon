# Average of Levels in Binary Tree
#
# Return the average value of each level of the tree, from top to bottom.
#
# https://leetcode.com/problems/average-of-levels-in-binary-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def averages(root):
    def go(n):
        if not n: return []
        a,b=go(n.left),go(n.right); o=[]
        for i in range(max(len(a),len(b))):
            p=[x[i] for x in (a,b) if i<len(x)]; o.append(sum(p)/len(p))
        return [n.val]+o
    return go(root)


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
    assert plain(averages(tree(3, 9, 20, None, None, 15, 7))) == [3, 14.5, 11]


def test_lower_level_on_the_left():
    assert plain(averages(tree(3, 9, 20, 15, 7))) == [3, 14.5, 11]


def test_one_node():
    assert plain(averages(tree(5))) == [5]


def test_negative_numbers():
    assert plain(averages(tree(0, -1, -2))) == [0, -1.5]


def test_one_per_level():
    assert plain(averages(tree(1, 2, None, 3))) == [1, 2, 3]


def test_three_on_a_level():
    assert plain(averages(tree(1, 2, 3, 4, 5, None, 9))) == [1, 2.5, 6]


def test_with_a_zero():
    assert plain(averages(tree(1, 0, 4))) == [1, 2]


def test_four_on_a_level():
    assert plain(averages(tree(0, 1, 2, 3, 3, 3, 4))) == [0, 1.5, 3.25]
