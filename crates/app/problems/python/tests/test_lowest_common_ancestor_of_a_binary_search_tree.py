# Tests for lowest_common_ancestor_of_a_binary_search_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from lowest_common_ancestor_of_a_binary_search_tree import TreeNode, common_ancestor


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
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, find(root, 2), find(root, 8)) is root


def test_one_is_the_answer():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, find(root, 2), find(root, 4)) is find(root, 2)


def test_deeper_down():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, find(root, 5), find(root, 3)) is find(root, 4)


def test_two_nodes():
    root = tree(2, 1)
    assert common_ancestor(root, find(root, 1), root) is root


def test_different_depths():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, find(root, 3), find(root, 0)) is find(root, 2)


def test_root_is_one_of_them():
    root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
    assert common_ancestor(root, root, find(root, 2)) is root
    assert common_ancestor(root, find(root, 8), root) is root


def test_random_1():
    assert common_value([25, 15, 26, 7, 16, None, 30, 4, 9, None, 17], 25, 4) == 25


def test_random_2():
    assert common_value([0, None, 10, 5, 23, 3, None, 11, None, None, None, None, 19], 19, 5) == 10


def test_random_3():
    assert common_value([19, 16, 20, 8, 17, None, 26, None, 9, None, None, 23, 30, None, 12], 23, 20) == 20


def test_random_4():
    assert common_value([4, 1, 22, None, None, 14, 27, 9, 19, 23, 29, None, 10], 29, 10) == 22


def test_random_5():
    assert common_value([22, 11, 27, 1, None, None, None, None, 6, 5], 22, 6) == 22


def test_random_6():
    assert common_value([13, 7, 24, None, None, 14, None, None, 23], 23, 13) == 13


def test_random_7():
    assert common_value([0, None, 30, 19, None, 4, 22, 1, 15, None, None, None, None, 10], 1, 0) == 0


def test_random_8():
    assert common_value([21, 5, 29, None, 6, 23, None, None, 17, None, 26, None, 19], 23, 6) == 21


def test_random_9():
    assert common_value([4, 1, 12, 0, None, None, 30, None, None, 19, None, 17, 23, 16, None, 20, None, 13], 17, 23) == 19


def test_random_10():
    assert common_value([7, 5, 9, None, None, None, 10], 5, 9) == 7


def test_random_11():
    assert common_value([23, 2, 29, 1, 15, None, None, None, None, 6, 18, 3, 12, None, None, None, None, None, 13, None, 14], 12, 29) == 23


def test_random_12():
    assert common_value([21, 17, 27, 13, None, None, 29, 11, None, None, None, 1], 11, 13) == 13


def test_random_13():
    assert common_value([21, 11, None, 9, None, 2], 11, 21) == 21


def test_random_14():
    assert common_value([4, 3, 17, 2, None, 5, 29, None, None, None, 9, 19, None, 8, 13], 4, 3) == 4


def test_random_15():
    assert common_value([6, 3, 14, 1, None, None, 16, None, None, None, 26, 18, 28, None, None, 27], 28, 3) == 6


def test_random_16():
    assert common_value([11, 4, 24, None, 8, 14], 11, 4) == 11


def test_random_17():
    assert common_value([0, None, 12, 2, 27, None, 7, 25, 30, 5, 11, 20, None, 29], 11, 12) == 12


def test_random_18():
    assert common_value([15, 14, 18, 10], 18, 15) == 15


def test_random_19():
    assert common_value([30, 20, None, 14, None, 13, None, 6, None, 5], 13, 30) == 30


def test_random_20():
    assert common_value([13, 2, 24], 2, 24) == 13


def test_random_21():
    assert common_value([28, 12, None, None, 19, 14], 12, 14) == 12


def test_random_22():
    assert common_value([4, 3, 10, None, None, 5, 21, None, None, 12, 26, None, 15], 3, 26) == 4


def test_random_23():
    assert common_value([14, 0, 21, None, 7, 20, 26, 1, 11, 17, None, 22, None, None, None, None, None, None, None, None, 24], 1, 11) == 7


def test_random_24():
    assert common_value([2, None, 28, 13, None, 12, 15, None, None, None, 18, None, 25], 15, 25) == 15


def test_random_25():
    assert common_value([8, 0, 24, None, None, 13, 29], 13, 0) == 8


def test_every_call_starts_fresh():
    tests = [test_example, test_one_is_the_answer, test_deeper_down, test_two_nodes,
             test_different_depths, test_root_is_one_of_them, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
