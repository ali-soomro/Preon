# Tests for invert_binary_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from invert_binary_tree import TreeNode, invert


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


def test_example():
    assert level_order(invert(tree(4, 2, 7, 1, 3, 6, 9))) == [4, 7, 2, 9, 6, 3, 1]


def test_small():
    assert level_order(invert(tree(2, 1, 3))) == [2, 3, 1]


def test_one_side():
    assert level_order(invert(tree(1, 2, None, 3))) == [1, None, 2, None, 3]


def test_uneven():
    assert level_order(invert(tree(1, 2, 3, None, 4))) == [1, 3, 2, None, None, 4]


def test_empty_or_not():
    assert level_order(invert(tree(1, 2))) == [1, None, 2]
    assert invert(None) is None


def test_one_node():
    assert level_order(invert(tree(5))) == [5]


def test_only_right():
    assert level_order(invert(tree(1, None, 2, None, 3))) == [1, 2, None, 3]


def test_equal_values():
    assert level_order(invert(tree(1, 1, 1, 1))) == [1, 1, 1, None, None, None, 1]


def test_random_1():
    assert level_order(invert(tree(7, 4, -5, None, None, -1, 4))) == [7, -5, 4, 4, -1]


def test_random_2():
    assert level_order(invert(tree(-3, 0, 7, -2, 5, None, None, 0, None, None, None, -7))) == [-3, 7, 0, None, None, 5, -2, None, None, None, 0, None, -7]


def test_random_3():
    assert level_order(invert(tree(5, 9, None, -4, None, -5, None, None, -2, -4, 5, None, None, 1))) == [5, None, 9, None, -4, None, -5, -2, None, 5, -4, None, 1]


def test_random_4():
    assert level_order(invert(tree(0, -5, 5, None, 2, None, -2, None, None, None, -2, None, 0, None, -3))) == [0, 5, -5, -2, None, 2, None, -2, None, None, None, 0, None, -3]


def test_random_5():
    assert level_order(invert(tree(-7, 4))) == [-7, None, 4]


def test_random_6():
    assert level_order(invert(tree(4, -8, None, 1, 7, None, 7, None, -7, None, 5))) == [4, None, -8, 7, 1, -7, None, 7, None, None, None, 5]


def test_random_7():
    assert level_order(invert(tree(4, -8))) == [4, None, -8]


def test_random_8():
    assert level_order(invert(tree(-1, -2, 7, -1, None, None, None, -6, None, None, -2))) == [-1, 7, -2, None, None, None, -1, None, -6, -2]


def test_random_9():
    assert level_order(invert(tree(9, 5))) == [9, None, 5]


def test_random_10():
    assert level_order(invert(tree(-2, -5, None, 7, 3, -6))) == [-2, None, -5, 3, 7, None, None, None, -6]


def test_random_11():
    assert level_order(invert(tree(7, -8, -4, -2, None, None, -3, None, None, 2, 8, -5, -9))) == [7, -4, -8, -3, None, None, -2, 8, 2, None, None, None, None, -9, -5]


def test_random_12():
    assert level_order(invert(tree(1, 8, 2, 6, -4, 1, None, 2, 3))) == [1, 2, 8, None, 1, -4, 6, None, None, None, None, 3, 2]


def test_random_13():
    assert level_order(invert(tree(-5, 5, -9, 8, None, -4, 7, None, -1))) == [-5, -9, 5, 7, -4, None, 8, None, None, None, None, -1]


def test_random_14():
    assert level_order(invert(tree(3, 7, -8, None, None, None, 2, None, -2, 3))) == [3, -8, 7, 2, None, None, None, -2, None, None, 3]


def test_random_15():
    assert level_order(invert(tree(-4, -5, -2, None, 7, -1, 8, None, -9, None, None, None, None, None, -9))) == [-4, -2, -5, 8, -1, 7, None, None, None, None, None, -9, None, -9]


def test_random_16():
    assert level_order(invert(tree(8, 4, 5, None, 6, -2, 6, 7, None, None, None, None, None, None, 6))) == [8, 5, 4, 6, -2, 6, None, None, None, None, None, None, 7, 6]


def test_random_17():
    assert level_order(invert(tree(3, None, 4, -1))) == [3, 4, None, None, -1]


def test_random_18():
    assert level_order(invert(tree(4, 6, None, -3, 9, None, -9, -2, 8, None, None, None, None, 4, None, -6))) == [4, None, 6, 9, -3, 8, -2, -9, None, None, 4, None, None, None, None, None, -6]


def test_random_19():
    assert level_order(invert(tree(8, -7, -8, None, None, None, 7, -3, -4, -9, 8, None, None, None, None, None, 3))) == [8, -8, -7, 7, None, None, None, -4, -3, None, None, 8, -9, 3]


def test_random_20():
    assert level_order(invert(tree(-6, 8, 9, 0, 4, None, 2, None, None, None, None, 1, 6))) == [-6, 9, 8, 2, None, 4, 0, 6, 1]


def test_random_21():
    assert level_order(invert(tree(6, -4, None, None, -3))) == [6, None, -4, -3]


def test_random_22():
    assert level_order(invert(tree(0, 5, -5, -2))) == [0, -5, 5, None, None, None, -2]


def test_random_23():
    assert level_order(invert(tree(-2, -2, -3, None, 9, -8, None, -4, None, -1))) == [-2, -3, -2, None, -8, 9, None, None, -1, None, -4]


def test_random_24():
    assert level_order(invert(tree(1, 0, -2, 3, None, 3, None, 7, None, None, -4, None, 0, None, -7))) == [1, -2, 0, None, 3, None, 3, -4, None, None, 7, -7, None, 0]


def test_random_25():
    assert level_order(invert(tree(9, 4, None, -5))) == [9, None, 4, None, -5]


def test_every_call_starts_fresh():
    assert level_order(invert(tree(5))) == [5]
    assert level_order(invert(tree(4, 6, None, -3, 9, None, -9, -2, 8, None, None, None, None, 4, None, -6))) == [4, None, 6, 9, -3, 8, -2, -9, None, None, 4, None, None, None, None, None, -6]
    assert level_order(invert(tree(2, 1, 3))) == [2, 3, 1]
    assert level_order(invert(tree(7, -8, -4, -2, None, None, -3, None, None, 2, 8, -5, -9))) == [7, -4, -8, -3, None, None, -2, 8, 2, None, None, None, None, -9, -5]
    assert level_order(invert(tree(-7, 4))) == [-7, None, 4]
    assert level_order(invert(tree(5))) == [5]
    assert level_order(invert(tree(4, 6, None, -3, 9, None, -9, -2, 8, None, None, None, None, 4, None, -6))) == [4, None, 6, 9, -3, 8, -2, -9, None, None, 4, None, None, None, None, None, -6]
