# Binary Search Tree Iterator
#
# Go through a binary search tree from the smallest value to the biggest, one at a
# time. next returns the next value, and has_next returns True if there is one. next
# is only used when there is. Try it without putting all the values in a list first.
#
# https://leetcode.com/problems/binary-search-tree-iterator
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class InOrder:
    def __init__(self, root): self.stack = []; self.push(root)
    def push(self, node):
        while node: self.stack.append(node); node = node.left
    def next(self):
        node = self.stack.pop(); self.push(node.right)
        return node.val
    def has_next(self): return bool(self.stack)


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


def everything(numbers):
    found = []
    while numbers.has_next():
        found.append(numbers.next())
        assert len(found) <= 100, "it never ends"
    return found


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    numbers = InOrder(tree(7, 3, 15, None, None, 9, 20))
    assert numbers.next() == 3
    assert numbers.next() == 7
    assert numbers.has_next() == True
    assert numbers.next() == 9
    assert numbers.has_next() == True
    assert numbers.next() == 15
    assert numbers.has_next() == True
    assert numbers.next() == 20
    assert numbers.has_next() == False


def test_one_node():
    assert plain(everything(InOrder(tree(5)))) == [5]


def test_only_left():
    assert plain(everything(InOrder(tree(3, 2, None, 1)))) == [1, 2, 3]


def test_only_right():
    assert plain(everything(InOrder(tree(1, None, 2, None, 3)))) == [1, 2, 3]


def test_asking_twice_moves_nothing():
    numbers = InOrder(tree(2, 1))
    assert numbers.has_next() == True
    assert numbers.has_next() == True
    assert numbers.next() == 1


def test_turning_back():
    assert plain(everything(InOrder(tree(6, 2, 8, 1, 4, None, None, None, None, 3, 5)))) == [1, 2, 3, 4, 5, 6, 8]


def test_with_a_zero():
    assert plain(everything(InOrder(tree(0, -1, 1)))) == [-1, 0, 1]
