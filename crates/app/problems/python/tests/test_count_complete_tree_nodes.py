# Tests for count_complete_tree_nodes.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from count_complete_tree_nodes import TreeNode, count_nodes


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


def test_three_nodes():
    assert count_nodes(tree(1, 2, 3)) == 3


def test_one_missing():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14)) == 14


def test_last_level_half_full():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)) == 11


def test_just_over_half():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)) == 12


def test_equal_values():
    assert count_nodes(tree(0, 0, 0, 0, 0)) == 5


def test_random_1():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17)) == 17


def test_random_2():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31)) == 31


def test_random_3():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19)) == 19


def test_random_4():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13)) == 13


def test_random_5():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16)) == 16


def test_random_6():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34)) == 34


def test_random_7():
    assert count_nodes(tree(1, 2, 3, 4, 5)) == 5


def test_random_8():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42)) == 42


def test_random_9():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9)) == 9


def test_random_10():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)) == 20


def test_random_11():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)) == 22


def test_random_12():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25)) == 25


def test_random_13():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8)) == 8


def test_random_14():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41)) == 41


def test_random_15():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38)) == 38


def test_random_16():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7)) == 7


def test_random_17():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43)) == 43


def test_random_18():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44)) == 44


def test_random_19():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24)) == 24


def test_random_20():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23)) == 23


def test_random_21():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26)) == 26


def test_random_22():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37)) == 37


def test_random_23():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33)) == 33


def test_random_24():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39)) == 39


def test_random_25():
    assert count_nodes(tree(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29)) == 29


def test_every_call_starts_fresh():
    tests = [test_example, test_empty_tree, test_one_node, test_two_nodes, test_three_nodes,
             test_one_missing, test_last_level_half_full, test_just_over_half, test_equal_values,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
