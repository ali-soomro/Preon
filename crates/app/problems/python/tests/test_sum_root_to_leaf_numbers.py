# Tests for sum_root_to_leaf_numbers.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from sum_root_to_leaf_numbers import TreeNode, sum_numbers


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
    assert sum_numbers(tree(1, 2, 3)) == 25


def test_longer():
    assert sum_numbers(tree(4, 9, 0, 5, 1)) == 1026


def test_one_node():
    assert sum_numbers(tree(7)) == 7


def test_ends_with_zero():
    assert sum_numbers(tree(1, 0)) == 10


def test_starts_with_zero():
    assert sum_numbers(tree(0, 1)) == 1


def test_only_right():
    assert sum_numbers(tree(4, None, 9, None, 5)) == 495


def test_full():
    assert sum_numbers(tree(1, 2, 3, 4, 5, 6, 7)) == 522


def test_leaves_on_different_levels():
    assert sum_numbers(tree(1, 2, 3, None, 4)) == 137


def test_zero_in_the_middle():
    assert sum_numbers(tree(1, 0, None, 5)) == 105


def test_zeros_at_the_start():
    assert sum_numbers(tree(0, 0, None, 0, 7)) == 7


def test_nine_digits():
    assert sum_numbers(tree(1, 2, None, 3, None, 4, None, 5, None, 6, None, 7, None, 8, None, 9)) == 123456789


def test_random_1():
    assert sum_numbers(tree(7, 4, 7, 7, 7, 4, None, None, None, 3)) == 8994


def test_random_2():
    assert sum_numbers(tree(5, 7, 8, None, None, 3, None, 3, 0)) == 11720


def test_random_3():
    assert sum_numbers(tree(7, 3, 6, None, None, 0, None, 0)) == 7673


def test_random_4():
    assert sum_numbers(tree(3, 6, None, 9, None, 3, 1, None, 0, 1)) == 73841


def test_random_5():
    assert sum_numbers(tree(1, 2, None, 6, 4, 0, 5, None, None, 0)) == 13989


def test_random_6():
    assert sum_numbers(tree(6, None, 3, None, 1, 2)) == 6312


def test_random_7():
    assert sum_numbers(tree(3, 5)) == 35


def test_random_8():
    assert sum_numbers(tree(8, None, 9)) == 89


def test_random_9():
    assert sum_numbers(tree(2, 7, 1)) == 48


def test_random_10():
    assert sum_numbers(tree(8, 7, 4, 5)) == 959


def test_random_11():
    assert sum_numbers(tree(9, 2)) == 92


def test_random_12():
    assert sum_numbers(tree(7, None, 5)) == 75


def test_random_13():
    assert sum_numbers(tree(7, 6)) == 76


def test_random_14():
    assert sum_numbers(tree(3, 4, 1, None, 1, 9, None, None, None, None, 3)) == 3534


def test_random_15():
    assert sum_numbers(tree(6, 3, None, 1, 9, 5, 7, None, 4)) == 19026


def test_random_16():
    assert sum_numbers(tree(8, 5, 4, None, None, None, 5)) == 930


def test_random_17():
    assert sum_numbers(tree(5, 2, 7, None, None, None, 3)) == 625


def test_random_18():
    assert sum_numbers(tree(7, 7, 7, 1, 7, 1, 6, None, 1)) == 10035


def test_random_19():
    assert sum_numbers(tree(3, 4, 8, None, 6, 7)) == 733


def test_random_20():
    assert sum_numbers(tree(5, 0, 5, None, None, 5, 2, None, None, None, 3)) == 6128


def test_random_21():
    assert sum_numbers(tree(8, 5, 4, None, 7, None, 7)) == 1704


def test_random_22():
    assert sum_numbers(tree(6, 5, 7, None, 3)) == 720


def test_random_23():
    assert sum_numbers(tree(8, None, 8, 5, 2, 3, None, 9, None, None, 8)) == 97367


def test_random_24():
    assert sum_numbers(tree(9, None, 8, None, 4)) == 984


def test_random_25():
    assert sum_numbers(tree(9, None, 0, 0, None, 6, None, None, 3)) == 90063


def test_every_call_starts_fresh():
    tests = [test_example, test_longer, test_one_node, test_ends_with_zero, test_starts_with_zero,
             test_only_right, test_full, test_leaves_on_different_levels, test_zero_in_the_middle,
             test_zeros_at_the_start, test_nine_digits, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
