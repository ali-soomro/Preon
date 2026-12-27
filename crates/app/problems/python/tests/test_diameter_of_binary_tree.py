# Tests for diameter_of_binary_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from diameter_of_binary_tree import TreeNode, diameter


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
    assert diameter(tree(1, 2, 3, 4, 5)) == 3


def test_two_nodes():
    assert diameter(tree(1, 2)) == 1


def test_one_node():
    assert diameter(tree(1)) == 0


def test_not_through_the_root():
    assert diameter(tree(1, 2, None, 3, 4, 5, None, None, 6, 7, None, None, 8)) == 6


def test_in_a_row():
    assert diameter(tree(1, 2, None, 3, None, 4)) == 3


def test_deep_on_the_right():
    assert diameter(tree(1, None, 2, None, 3, 4, 5, 6, None, None, 7, 8, None, None, 9)) == 6


def test_only_right():
    assert diameter(tree(1, None, 2, None, 3)) == 2


def test_three_nodes():
    assert diameter(tree(1, 2, 3)) == 2


def test_full():
    assert diameter(tree(1, 2, 3, 4, 5, 6, 7)) == 4


def test_equal_values():
    assert diameter(tree(1, 1, 1, 1)) == 3


def test_long_arm_and_short_arm():
    assert diameter(tree(1, 2, 3, 4, None, None, None, 5)) == 4


def test_random_1():
    assert diameter(tree(6, 8, 3, None, 4, 3, 2, None, 9, 4, None, None, None, 5, None, 2, 2, 1, 9, None, None, None, 1)) == 10


def test_random_2():
    assert diameter(tree(4, 3, 9)) == 2


def test_random_3():
    assert diameter(tree(5, 1, 6, 6, 6, 5, None, None, None, 0)) == 5


def test_random_4():
    assert diameter(tree(4, 7, 8, None, 0, 9, 5, 8, 4)) == 5


def test_random_5():
    assert diameter(tree(1, None, 1, 0, None, 5)) == 3


def test_random_6():
    assert diameter(tree(5, 4, None, None, 8, None, 7, 5)) == 4


def test_random_7():
    assert diameter(tree(8, 2, 1, None, 9, None, 5)) == 4


def test_random_8():
    assert diameter(tree(3, 2, 7, 6, 0, 2, None, 6)) == 5


def test_random_9():
    assert diameter(tree(7, 2, 2, None, None, None, 0)) == 3


def test_random_10():
    assert diameter(tree(8, 0, None, 8, None, 6, 5)) == 3


def test_random_11():
    assert diameter(tree(4, None, 7, 1, None, None, 3)) == 3


def test_random_12():
    assert diameter(tree(1, 6, 4, None, 5, 3, None, None, None, 9, 4, 8, None, 1, 6, None, None, None, None, None, 3)) == 7


def test_random_13():
    assert diameter(tree(7, 5, None, 7, 4, 4, 1, None, 6, 3, 3, None, 1, None, None, None, None, 6, 3, None, 7, None, None, None, None, None, 4)) == 7


def test_random_14():
    assert diameter(tree(3, 4, None, 3, 6, 9, None, 7, 2, 4, 8, None, None, None, 1)) == 6


def test_random_15():
    assert diameter(tree(4, None, 9, 0, 0, None, 3)) == 3


def test_random_16():
    assert diameter(tree(2, 5, None, None, 5, 0, 4, None, 1, None, 4, None, 2)) == 5


def test_random_17():
    assert diameter(tree(2, 2, None, 7, None, 8, None, None, 0)) == 4


def test_random_18():
    assert diameter(tree(7, 7, 0, None, 5, None, None, 7, 9, 2, None, None, None, 8)) == 6


def test_random_19():
    assert diameter(tree(1, None, 7, 0, 8, 4, None, None, None, 1, 7, None, None, 4, 6, 8, None, None, 3)) == 6


def test_random_20():
    assert diameter(tree(5, 1, None, 4, 0, 0, None, 9, None, 2, 5, None, None, None, None, 4, 9)) == 6


def test_random_21():
    assert diameter(tree(0, 1, 1, 4, 5, None, 8, 5, 9, 9)) == 5


def test_random_22():
    assert diameter(tree(6, 3, 0)) == 2


def test_random_23():
    assert diameter(tree(1, 6, None, 5, None, 5, None, None, 5)) == 4


def test_random_24():
    assert diameter(tree(1, 8, 4, 0, 1, 9, None, 1, 1, None, 3, None, None, None, None, None, None, None, 5)) == 6


def test_random_25():
    assert diameter(tree(7, 0, 8, None, 2, None, None, 3, 2, 5, None, None, 6, None, 8, None, 3, None, 1)) == 7


def test_every_call_starts_fresh():
    tests = [test_example, test_two_nodes, test_one_node, test_not_through_the_root, test_in_a_row,
             test_deep_on_the_right, test_only_right, test_three_nodes, test_full, test_equal_values,
             test_long_arm_and_short_arm, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
