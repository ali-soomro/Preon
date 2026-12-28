# Tests for binary_tree_maximum_path_sum.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from binary_tree_maximum_path_sum import TreeNode, best_path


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
    assert best_path(tree(-10, 9, 20, None, None, 15, 7)) == 42


def test_all_nodes():
    assert best_path(tree(1, 2, 3)) == 6


def test_one_negative_node():
    assert best_path(tree(-3)) == -3


def test_all_negative():
    assert best_path(tree(-2, -1)) == -1


def test_better_without_a_child():
    assert best_path(tree(2, -1)) == 2


def test_long_way():
    assert best_path(tree(5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1)) == 48


def test_through_a_negative_node():
    assert best_path(tree(-1, 5, 6)) == 10


def test_only_one_child_helps():
    assert best_path(tree(1, 2, -5)) == 3


def test_zero_beats_negative():
    assert best_path(tree(-1, 0, -2)) == 0


def test_only_down_one_side():
    assert best_path(tree(1, 2, None, 3)) == 6


def test_below_the_root():
    assert best_path(tree(-20, 4, None, 5, 6)) == 15


def test_best_is_one_leaf():
    assert best_path(tree(-5, -6, 9, -7, -8, -9, -10)) == 9


def test_cant_use_three_branches():
    assert best_path(tree(10, 5, None, 4, 3)) == 19


def test_big_dip_isnt_worth_it():
    assert best_path(tree(-100, 30, 40)) == 40


def test_random_1():
    assert best_path(tree(11, 5, None, -3, -7)) == 16


def test_random_2():
    assert best_path(tree(6, -12, 2, 7)) == 8


def test_random_3():
    assert best_path(tree(10, None, 9, 9, None, 1)) == 29


def test_random_4():
    assert best_path(tree(-9, 9, None, 9)) == 18


def test_random_5():
    assert best_path(tree(11, 8, -3, 10, -5, None, 2, None, None, None, None, -2, None, None, 7)) == 33


def test_random_6():
    assert best_path(tree(9, 7, 5, None, None, None, 1, -2)) == 22


def test_random_7():
    assert best_path(tree(-4, -1, -6, 5, None, -4, None, None, 2, None, None, 9)) == 16


def test_random_8():
    assert best_path(tree(-1, 2, 6, 2, None, None, -12, -2, None, None, None, None, 1)) == 9


def test_random_9():
    assert best_path(tree(-11, None, 5, -9, None, None, 1)) == 5


def test_random_10():
    assert best_path(tree(3, -11, None, 10, None, 9)) == 19


def test_random_11():
    assert best_path(tree(7, 12, 8, None, -4, -5, 9, None, None, None, None, 10, 8)) == 46


def test_random_12():
    assert best_path(tree(2, 11, -4, None, -6, 8, None, 11)) == 22


def test_random_13():
    assert best_path(tree(7, None, 12)) == 19


def test_random_14():
    assert best_path(tree(9, 11, -2, None, 8, 5, None, None, -7)) == 31


def test_random_15():
    assert best_path(tree(8, 5, 0, 8, -11, 3)) == 24


def test_random_16():
    assert best_path(tree(-1, -7, 7, 1, -7, None, -4, None, None, None, None, 0)) == 7


def test_random_17():
    assert best_path(tree(-6, -3)) == -3


def test_random_18():
    assert best_path(tree(-10, None, 12, -10)) == 12


def test_random_19():
    assert best_path(tree(1, None, -7, -1)) == 1


def test_random_20():
    assert best_path(tree(-9, 11, None, 3)) == 14


def test_random_21():
    assert best_path(tree(9, None, -7)) == 9


def test_random_22():
    assert best_path(tree(2, 8, -9, None, None, -2)) == 10


def test_random_23():
    assert best_path(tree(-10, None, -7, -6, -12, -12, None, -3, None, None, None, -11, None, -6)) == -3


def test_random_24():
    assert best_path(tree(7, -5, 0, None, None, 7)) == 14


def test_random_25():
    assert best_path(tree(3, -4, -12, None, None, None, -6, -4, -1)) == 3


def test_every_call_starts_fresh():
    tests = [test_example, test_all_nodes, test_one_negative_node, test_all_negative,
             test_better_without_a_child, test_long_way, test_through_a_negative_node,
             test_only_one_child_helps, test_zero_beats_negative, test_only_down_one_side,
             test_below_the_root, test_best_is_one_leaf, test_cant_use_three_branches,
             test_big_dip_isnt_worth_it, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
