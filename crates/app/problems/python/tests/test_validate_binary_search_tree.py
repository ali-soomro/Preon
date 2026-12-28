# Tests for validate_binary_search_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from validate_binary_search_tree import TreeNode, is_search_tree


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
    assert is_search_tree(tree(2, 1, 3)) == True


def test_wrong_side():
    assert is_search_tree(tree(5, 1, 4, None, None, 3, 6)) == False


def test_wrong_further_down():
    assert is_search_tree(tree(5, 4, 6, None, None, 3, 7)) == False


def test_equal_isnt_allowed():
    assert is_search_tree(tree(2, 2)) == False


def test_deeper():
    assert is_search_tree(tree(8, 3, 10, 1, 6, None, 14, None, None, 4, 7)) == True


def test_one_node():
    assert is_search_tree(tree(1)) == True


def test_too_big_for_the_root():
    assert is_search_tree(tree(5, 3, 7, 1, 6)) == False


def test_three_levels_down():
    assert is_search_tree(tree(5, 1, None, None, 3, 2, 6)) == False


def test_equal_on_the_right():
    assert is_search_tree(tree(2, None, 2)) == False


def test_zero_is_a_limit_too():
    assert is_search_tree(tree(0, None, -1)) == False


def test_negative_root():
    assert is_search_tree(tree(-5)) == True


def test_smallest_possible_number():
    assert is_search_tree(tree(-2_147_483_648)) == True


def test_biggest_possible_number_on_the_right():
    assert is_search_tree(tree(0, None, 2_147_483_647)) == True


def test_too_small_for_the_root():
    assert is_search_tree(tree(5, 3, 8, None, None, 4)) == False


def test_only_right():
    assert is_search_tree(tree(1, None, 2, None, 3)) == True


def test_random_1():
    assert is_search_tree(tree(5, -19, 15, None, -10)) == True


def test_random_2():
    assert is_search_tree(tree(-20, None, 20, -12, None, None, -3, None, 9, None, 14)) == True


def test_random_3():
    assert is_search_tree(tree(8, 4)) == True


def test_random_4():
    assert is_search_tree(tree(14, -10, None, -18, 7, None, None, -8)) == True


def test_random_5():
    assert is_search_tree(tree(-18, None, -7, -15, 4, -17, -10, None, 15, None, None, None, None, None, 16)) == True


def test_random_6():
    assert is_search_tree(tree(-3, None, 9)) == True


def test_random_7():
    assert is_search_tree(tree(-11, -17, 11, -20, None, -2, None, None, None, -10, 5)) == True


def test_random_8():
    assert is_search_tree(tree(-16, None, 13, -3, 14, -10, 10)) == True


def test_random_9():
    assert is_search_tree(tree(19, -19)) == True


def test_random_10():
    assert is_search_tree(tree(4, -11, None, -18, 7)) == False


def test_random_11():
    assert is_search_tree(tree(-11, None, 9, 0)) == True


def test_random_12():
    assert is_search_tree(tree(6, 3, 19, -5, None, None, None, -10)) == True


def test_random_13():
    assert is_search_tree(tree(20, -17, 10, None, 2, None, 13, 1, 6, None, None, -8)) == False


def test_random_14():
    assert is_search_tree(tree(-8, None, 0)) == True


def test_random_15():
    assert is_search_tree(tree(17, -10, None, None, 9, -5)) == True


def test_random_16():
    assert is_search_tree(tree(17, -9, None, -11, -8, -13, None, None, -19, -18)) == False


def test_random_17():
    assert is_search_tree(tree(10, -15, 14, -19, 4, None, None, None, None, -8, None, -6, -1)) == False


def test_random_18():
    assert is_search_tree(tree(-11, -12, -16, -18, None, None, 12, None, None, 7, None, 2, 8)) == False


def test_random_19():
    assert is_search_tree(tree(12, -18, 15, None, -6, None, 18, -14, -2, None, None, None, -14)) == False


def test_random_20():
    assert is_search_tree(tree(-6, -17, 8, None, 3, -2, 15, None, None, None, 4, None, 19)) == False


def test_random_21():
    assert is_search_tree(tree(-16, None, 8, 5, None, None, 7, None, 13)) == False


def test_random_22():
    assert is_search_tree(tree(10, -3, None, 1)) == False


def test_random_23():
    assert is_search_tree(tree(-2, -14, -1, -19, None, None, 6, None, -28, None, 13, None, None, None, 19)) == False


def test_random_24():
    assert is_search_tree(tree(14, -11, 20, -1, -9, None, None, -19)) == False


def test_random_25():
    assert is_search_tree(tree(19, 10, None, 7, None, -13, None, None, 2, -8, None, None, 5, -3)) == False


def test_every_call_starts_fresh():
    tests = [test_example, test_wrong_side, test_wrong_further_down, test_equal_isnt_allowed,
             test_deeper, test_one_node, test_too_big_for_the_root, test_three_levels_down,
             test_equal_on_the_right, test_zero_is_a_limit_too, test_negative_root,
             test_smallest_possible_number, test_biggest_possible_number_on_the_right,
             test_too_small_for_the_root, test_only_right, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
