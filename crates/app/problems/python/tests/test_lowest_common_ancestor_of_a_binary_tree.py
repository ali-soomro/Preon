# Tests for lowest_common_ancestor_of_a_binary_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from lowest_common_ancestor_of_a_binary_tree import TreeNode, common_ancestor


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def find(root, value):
    """The node with this value."""
    if root is None or root.val == value:
        return root
    return find(root.left, value) or find(root.right, value)


def common_value(items, p, q):
    # The value of the answer for the nodes with these two values.
    root = tree(*items)
    found = common_ancestor(root, find(root, p), find(root, q))
    assert found and find(root, found.val) is found
    return found.val


def test_example():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 5), find(root, 1)) is root


def test_one_is_the_answer():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 5), find(root, 4)) is find(root, 5)


def test_deeper_down():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 7), find(root, 4)) is find(root, 2)


def test_two_nodes():
    root = tree(1, 2)
    assert common_ancestor(root, root, find(root, 2)) is root


def test_different_depths():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 6), find(root, 4)) is find(root, 5)


def test_with_a_zero():
    root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
    assert common_ancestor(root, find(root, 0), find(root, 8)) is find(root, 1)


def test_second_is_above_the_first():
    assert common_value([1, 2, 3, 4], 4, 2) == 2


def test_in_a_row():
    assert common_value([1, None, 2, None, 3, None, 4], 4, 3) == 3


def test_far_apart():
    assert common_value([1, 2, 3, 4, None, None, 5, 6, None, None, 7], 6, 7) == 1


def test_not_a_search_tree():
    assert common_value([1, 9, 2, 8, 3], 3, 8) == 9


def test_random_1():
    assert common_value([26, 28, 2, 29, 11, None, 20], 2, 29) == 26


def test_random_2():
    assert common_value([25, 7, None, 22, 28, None, None, 10, 15, None, 11, 18, 4, 6, None, 29], 15, 18) == 15


def test_random_3():
    assert common_value([5, 0, 7, None, 20], 7, 5) == 5


def test_random_4():
    assert common_value([29, 16, 14, 0, 7, 8, 27, 18, None, 9, 15, None, 2], 29, 2) == 29


def test_random_5():
    assert common_value([27, 20, 6, 14, None, 29, 24, None, None, 10, 18, None, 30, None, 16], 27, 30) == 27


def test_random_6():
    assert common_value([24, 9, 27, None, 15, 14, 4, 7, None, None, 25, None, None, 17, 19], 19, 27) == 24


def test_random_7():
    assert common_value([8, 17, 30, None, 2, 13, 25, 20, None, None, None, None, None, 15, None, 18], 2, 25) == 8


def test_random_8():
    assert common_value([25, 13, 6, 1, None, None, None, 11, 19, None, None, None, 23], 23, 25) == 25


def test_random_9():
    assert common_value([2, 10, 24, 28, None, 17, 7, 29, None, None, None, 12], 17, 24) == 24


def test_random_10():
    assert common_value([28, None, 19, 11], 19, 11) == 19


def test_random_11():
    assert common_value([21, None, 20, None, 23, 27], 27, 23) == 23


def test_random_12():
    assert common_value([26, 23, None, None, 19, 11, 29, 7, 15, None, None, 24], 15, 24) == 11


def test_random_13():
    assert common_value([1, 7, 13, 10, None, 25, 26, None, None, None, 12, None, None, 6, None, None, 30], 1, 6) == 1


def test_random_14():
    assert common_value([7, 19, 1, None, 28, 27, 26, 11, None, None, 5, None, 23, 4, 9], 23, 4) == 7


def test_random_15():
    assert common_value([26, 5, 6, None, 0, 23, 15, None, None, 2, None, None, None, None, 13], 13, 15) == 6


def test_random_16():
    assert common_value([16, 14, 17], 16, 14) == 16


def test_random_17():
    assert common_value([14, 21, None, 15, 23, None, None, 7], 7, 15) == 21


def test_random_18():
    assert common_value([11, 25, 14, 12, 28, 17, 4, 20, 8, None, None, None, None, None, None, 13], 8, 17) == 11


def test_random_19():
    assert common_value([21, 9, 14, 2, 0, None, 28, None, None, 1], 0, 14) == 21


def test_random_20():
    assert common_value([8, 1, 6, 16, 24], 6, 16) == 8


def test_random_21():
    assert common_value([3, 16, 24, None, None, None, 22], 3, 16) == 3


def test_random_22():
    assert common_value([12, 9, 1, 4, 5, None, 10, 28, None, 18, None, None, 3, 13], 13, 28) == 28


def test_random_23():
    assert common_value([22, 26, 12, None, 1], 1, 22) == 22


def test_random_24():
    assert common_value([13, 28, 26, 24, None, 2, None, 5, 27, None, None, None, 3, None, 18, 30], 24, 28) == 28


def test_random_25():
    assert common_value([21, 27, 5, 29, 9, None, None, None, 8, None, None, 16, 20, 15, None, None, None, None, 11], 16, 8) == 8


def test_every_call_starts_fresh():
    tests = [test_example, test_one_is_the_answer, test_deeper_down, test_two_nodes,
             test_different_depths, test_with_a_zero, test_second_is_above_the_first, test_in_a_row,
             test_far_apart, test_not_a_search_tree, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
