# Tests for kth_smallest_element_in_a_bst.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from kth_smallest_element_in_a_bst import TreeNode, kth_smallest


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
    assert kth_smallest(tree(3, 1, 4, None, 2), 1) == 1


def test_in_the_middle():
    assert kth_smallest(tree(5, 3, 6, 2, 4, None, None, 1), 3) == 3


def test_the_biggest():
    assert kth_smallest(tree(2, 1, 3), 3) == 3


def test_one_node():
    assert kth_smallest(tree(9), 1) == 9


def test_the_root():
    assert kth_smallest(tree(5, 3, 6, 2, 4, None, None, 1), 5) == 5


def test_with_gaps():
    assert kth_smallest(tree(20, 10, 30), 2) == 20


def test_negative():
    assert kth_smallest(tree(0, -50, 8, None, -3), 2) == -3


def test_zero_counts():
    assert kth_smallest(tree(5, 0, 8), 1) == 0


def test_only_left():
    assert kth_smallest(tree(3, 2, None, 1), 2) == 2


def test_only_right():
    assert kth_smallest(tree(1, None, 2, None, 3), 2) == 2


def test_smallest_isnt_a_leaf():
    assert kth_smallest(tree(9, 1, None, None, 5), 1) == 1


def test_just_after_the_root():
    assert kth_smallest(tree(5, 2, 9, 1, 3, 7), 5) == 7


def test_all_negative():
    assert kth_smallest(tree(-5, -8, -2), 3) == -2


def test_random_1():
    assert kth_smallest(tree(37, 20), 1) == 20


def test_random_2():
    assert kth_smallest(tree(37, -4, 40, None, 10, None, None, 9), 5) == 40


def test_random_3():
    assert kth_smallest(tree(-20, None, 2, None, 34, 21, 38), 3) == 21


def test_random_4():
    assert kth_smallest(tree(-17, None, 35, 25, None, -14, None, None, -2, None, 9), 5) == 25


def test_random_5():
    assert kth_smallest(tree(-6, -16, 34, None, None, -4, 39, None, 24, 36, None, 3, 26, None, None, None, 13), 2) == -6


def test_random_6():
    assert kth_smallest(tree(11, -4, 39, None, -3, 13, 40, None, None, None, 22), 3) == 11


def test_random_7():
    assert kth_smallest(tree(-15, None, 16, -8, 38, None, 9), 3) == 9


def test_random_8():
    assert kth_smallest(tree(39, -15, None, -20, 2, None, None, None, 15), 4) == 15


def test_random_9():
    assert kth_smallest(tree(20, 11, 39, -7, None, None, None, -8), 2) == -7


def test_random_10():
    assert kth_smallest(tree(-10, -18, 16, None, None, 9, 37, 7, None, 30), 7) == 37


def test_random_11():
    assert kth_smallest(tree(24, -17, 27, None, 6, 26, 37, -9, 15, None, None, 31, None, None, None, None, 18), 3) == 6


def test_random_12():
    assert kth_smallest(tree(21, 3, 22, -9, None, None, None, -18, -5, -20), 1) == -20


def test_random_13():
    assert kth_smallest(tree(8, -14, 13, None, None, 11, 26, None, None, None, 34, None, 36), 2) == 8


def test_random_14():
    assert kth_smallest(tree(31, 23, 39, 10, 29, 33, None, -14, 15, None, None, None, None, None, -9, None, None, None, 1), 5) == 15


def test_random_15():
    assert kth_smallest(tree(-9, None, 39), 1) == -9


def test_random_16():
    assert kth_smallest(tree(9, None, 19), 2) == 19


def test_random_17():
    assert kth_smallest(tree(26, 21, 27, 4, 23, None, 31, -5, 20, None, None, None, None, None, 3, 7), 8) == 26


def test_random_18():
    assert kth_smallest(tree(0, -10, 29, None, -6, 7, None, None, -4, None, 21, -5, -1, 17, None, None, None, None, None, 14), 7) == 7


def test_random_19():
    assert kth_smallest(tree(-16, -20, 26), 1) == -20


def test_random_20():
    assert kth_smallest(tree(38, 25, None, 12), 1) == 12


def test_random_21():
    assert kth_smallest(tree(9, None, 40, 35, None, 17, 36), 3) == 35


def test_random_22():
    assert kth_smallest(tree(-8, -11, 35, None, None, 8, None, None, 12, 11, 15), 4) == 11


def test_random_23():
    assert kth_smallest(tree(24, 12, 29, 6, None, 26, 35, -17, None, None, None, None, None, None, -5), 5) == 24


def test_random_24():
    assert kth_smallest(tree(25, -9, 38, -17, 5, 27, None, None, None, -1, None, None, 36), 4) == 5


def test_random_25():
    assert kth_smallest(tree(6, -15, 33, None, -7, 19, None, None, -6, None, 32, None, 1), 7) == 32


def test_every_call_starts_fresh():
    tests = [test_example, test_in_the_middle, test_the_biggest, test_one_node, test_the_root,
             test_with_gaps, test_negative, test_zero_counts, test_only_left, test_only_right,
             test_smallest_isnt_a_leaf, test_just_after_the_root, test_all_negative, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
