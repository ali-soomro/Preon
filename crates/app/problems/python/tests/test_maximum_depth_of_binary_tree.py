# Tests for maximum_depth_of_binary_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from maximum_depth_of_binary_tree import TreeNode, depth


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
    assert depth(tree(3, 9, 20, None, None, 15, 7)) == 3


def test_one_side():
    assert depth(tree(1, None, 2)) == 2


def test_empty():
    assert depth(None) == 0


def test_one_node():
    assert depth(tree(1)) == 1


def test_left_is_deeper():
    assert depth(tree(1, 2, 3, 4, None, None, None, 5)) == 4


def test_with_a_bend():
    assert depth(tree(1, 2, None, None, 3)) == 3


def test_zeros_count():
    assert depth(tree(0, 0)) == 2


def test_full():
    assert depth(tree(1, 2, 3, 4, 5, 6, 7)) == 3


def test_only_right():
    assert depth(tree(1, None, 2, None, 3, None, 4)) == 4


def test_right_is_deeper():
    assert depth(tree(1, 2, 3, None, None, None, 4)) == 3


def test_negative_numbers():
    assert depth(tree(-1, -2)) == 2


def test_hundred_in_a_row():
    root = tree(100)
    for value in range(99):
        root = TreeNode(value, root)
    assert depth(root) == 100


def test_random_1():
    assert depth(tree(7, 3, 5, -9, 0, 5, 5, -3, 1, -7, None, None, 9, None, -8, None, None, None, None, None, -2, None, None, None, None, None, 2)) == 6


def test_random_2():
    assert depth(tree(9, 1, -2, None, -5, -4, None, None, -6, -3)) == 4


def test_random_3():
    assert depth(tree(-8, 6, 9, 9, 2, 1, -7, None, None, None, None, 4, None, -7, None, -2, -4, None, None, None, None, 8)) == 6


def test_random_4():
    assert depth(tree(-5, 5, 5, -5, None, None, 3, 1, 2, -7, 6, None, 6, None, None, 5)) == 5


def test_random_5():
    assert depth(tree(-8, 5, 9, 1, 2, 5, -2, None, None, -1, 3, 8, -1, None, None, None, None, None, None, None, None, -7, 5, None, None, 4)) == 6


def test_random_6():
    assert depth(tree(-6, -3, -4, -6, -9)) == 3


def test_random_7():
    assert depth(tree(-4, -8)) == 2


def test_random_8():
    assert depth(tree(6, 4, None, -5, None, 2, -2, 5, 3, -4)) == 5


def test_random_9():
    assert depth(tree(5, 7, -5, None, -2, 4, -8, None, None, -7, -3, -7, 2, 7, None, None, None, -9, None, None, None, None, None, -7, None, None, -9)) == 7


def test_random_10():
    assert depth(tree(4, 4, 7, 0, -9, -7, None, None, None, 7, None, -3, None, None, None, None, 5)) == 5


def test_random_11():
    assert depth(tree(-3, -5, -2)) == 2


def test_random_12():
    assert depth(tree(-5, 5, None, -4)) == 3


def test_random_13():
    assert depth(tree(8, 2, 0, -8, -3, None, 0, -8, 5, None, 8)) == 4


def test_random_14():
    assert depth(tree(5, None, -2)) == 2


def test_random_15():
    assert depth(tree(6, 1, 7, -3, -8, -8, 4, -5, None, None, None, None, None, -4, None, None, 2, None, -9)) == 5


def test_random_16():
    assert depth(tree(-1, 3, -6, -4, None, 4, 3, None, 0, -3, None, -1, 5, None, None, None, None, None, None, -3)) == 5


def test_random_17():
    assert depth(tree(-6, -6, 6, 3, None, None, 8, 9, -9, None, None, 2, -4, None, None, None, -9, -9, None, None, None, -2)) == 7


def test_random_18():
    assert depth(tree(6, -9, -9, None, None, 4)) == 3


def test_random_19():
    assert depth(tree(-1, 2, -4, None, None, -9, 5, 1, -7, None, 9, None, None, -8, -7, None, 1, None, None, None, None, None, -7, -5, None, None, 8)) == 8


def test_random_20():
    assert depth(tree(-2, None, 3, None, -6)) == 3


def test_random_21():
    assert depth(tree(-1, 4, -5, None, None, -8, None, 2)) == 4


def test_random_22():
    assert depth(tree(-8, None, -2, -3, 1, -3, 5, None, None, None, None, -5, 2, None, None, 2, -8, 7)) == 7


def test_random_23():
    assert depth(tree(5, 3, 7, 5, -4, -6, None, None, None, -4, None, None, 4)) == 4


def test_random_24():
    assert depth(tree(-4, -9, -3, None, -5, None, 2)) == 3


def test_random_25():
    assert depth(tree(9, 7, -6, None, 6, -4, 1, 4, -8, None, -6, None, None, None, None, None, None, None, 7, 2, None, None, 2)) == 7


def test_every_call_starts_fresh():
    tests = [test_example, test_one_side, test_empty, test_one_node, test_left_is_deeper,
             test_with_a_bend, test_zeros_count, test_full, test_only_right, test_right_is_deeper,
             test_negative_numbers, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
