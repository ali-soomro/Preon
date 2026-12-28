# Tests for path_sum.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from path_sum import TreeNode, has_path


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
    assert has_path(tree(5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1), 22) == True


def test_no_such_path():
    assert has_path(tree(1, 2, 3), 5) == False


def test_empty_tree():
    assert has_path(None, 0) == False


def test_stops_before_a_leaf():
    assert has_path(tree(1, 2), 1) == False


def test_negative_numbers():
    assert has_path(tree(-2, None, -3), -5) == True


def test_goes_over_and_comes_back():
    assert has_path(tree(5, 9, None, -4), 10) == True


def test_one_node():
    assert has_path(tree(1), 1) == True


def test_right_child_only():
    assert has_path(tree(1, None, 2), 1) == False


def test_one_node_with_another_value():
    assert has_path(tree(1), 2) == False


def test_root_is_zero_but_no_leaf():
    assert has_path(tree(0, 1), 0) == False


def test_last_leaf():
    assert has_path(tree(1, 2, 3, 4, 5, 6, 7), 11) == True


def test_starting_below_the_root():
    assert has_path(tree(1, 2, 3, 4), 6) == False


def test_adds_up_to_zero():
    assert has_path(tree(1, -2, None, 1), 0) == True


def test_negative_target_not_there():
    assert has_path(tree(-2, -3, 1), -2) == False


def test_random_1():
    assert has_path(tree(1, -3, -4, None, -3, None, -2, 0, None, 1), -5) == True


def test_random_2():
    assert has_path(tree(-5, -2), -7) == True


def test_random_3():
    assert has_path(tree(4, -4, 4, 4, None, -4, -4, 9, 7, None, None, None, 3), 4) == True


def test_random_4():
    assert has_path(tree(3, -4, 5, 7, 5, -3, None, None, None, None, 8, None, None, 2), 15) == False


def test_random_5():
    assert has_path(tree(2, -5, 8, 2, 0, None, None, None, None, 9, None, 5), 10) == True


def test_random_6():
    assert has_path(tree(4, 9, 9, 2, 8, 0, None, None, 8, None, None, None, None, None, 1), 24) == True


def test_random_7():
    assert has_path(tree(0, -2, -3, 9), 7) == True


def test_random_8():
    assert has_path(tree(-3, 0, None, -4, -3, 4, -5, -5, 6), -3) == True


def test_random_9():
    assert has_path(tree(1, -5, -5, None, None, 9, None, None, 8, None, 0, 0), -4) == True


def test_random_10():
    assert has_path(tree(7, -2, 4, -5, None, -3, 7, 2, None, -1, 9), 2) == True


def test_random_11():
    assert has_path(tree(-2, 3, None, None, 0, 4, -5, None, -2, -1, 1, None, None, None, -5), 1) == False


def test_random_12():
    assert has_path(tree(4, 3, None, None, -4), 7) == False


def test_random_13():
    assert has_path(tree(-3, 1, 8), 5) == True


def test_random_14():
    assert has_path(tree(-3, -4, 2, None, None, None, 0), -1) == True


def test_random_15():
    assert has_path(tree(-3, 8), 0) == False


def test_random_16():
    assert has_path(tree(7, None, -3, 3, 0, None, 0), 7) == True


def test_random_17():
    assert has_path(tree(-3, 3, 0, None, None, None, 3, None, 5), -3) == False


def test_random_18():
    assert has_path(tree(-2, -1), -3) == True


def test_random_19():
    assert has_path(tree(-5, -3, None, 2), -5) == False


def test_random_20():
    assert has_path(tree(1, 3, -4, 8, None, 4, None, None, 8, None, None, -1, 5), 0) == False


def test_random_21():
    assert has_path(tree(0, 1, 0, 9), 1) == False


def test_random_22():
    assert has_path(tree(8, None, 2), 0) == False


def test_random_23():
    assert has_path(tree(8, -1), 8) == False


def test_random_24():
    assert has_path(tree(9, 8, None, 8, -5, None, -5, 5, None, -2, None, 3), 17) == False


def test_random_25():
    assert has_path(tree(0, 8, -2), 0) == False


def test_every_call_starts_fresh():
    tests = [test_example, test_no_such_path, test_empty_tree, test_stops_before_a_leaf,
             test_negative_numbers, test_goes_over_and_comes_back, test_one_node, test_right_child_only,
             test_one_node_with_another_value, test_root_is_zero_but_no_leaf, test_last_leaf,
             test_starting_below_the_root, test_adds_up_to_zero, test_negative_target_not_there,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
