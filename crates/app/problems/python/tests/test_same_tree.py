# Tests for same_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from same_tree import TreeNode, same_tree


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
    assert same_tree(tree(1, 2, 3), tree(1, 2, 3)) == True


def test_other_side():
    assert same_tree(tree(1, 2), tree(1, None, 2)) == False


def test_other_values():
    assert same_tree(tree(1, 2, 1), tree(1, 1, 2)) == False


def test_both_empty():
    assert same_tree(None, None) == True


def test_one_empty():
    assert same_tree(tree(1), None) == False


def test_differs_far_down():
    assert same_tree(tree(1, 2, 3, 4, 5), tree(1, 2, 3, 4, 6)) == False


def test_one_node_more():
    assert same_tree(tree(1, 2, 3), tree(1, 2, 3, 4)) == False


def test_other_side_same_value():
    assert same_tree(tree(1, 1), tree(1, None, 1)) == False


def test_first_is_empty():
    assert same_tree(None, tree(1)) == False


def test_one_node():
    assert same_tree(tree(4), tree(4)) == True


def test_other_root():
    assert same_tree(tree(1, 2, 3), tree(4, 2, 3)) == False


def test_first_has_one_node_more():
    assert same_tree(tree(1, 2, 3, 4), tree(1, 2, 3)) == False


def test_gaps_in_the_same_places():
    assert same_tree(tree(1, None, 2, 3), tree(1, None, 2, 3)) == True


def test_same_order_other_shape():
    assert same_tree(tree(1, 2, None, 3), tree(1, 2, 3)) == False


def test_random_1():
    assert same_tree(tree(1, 3, None, 4, 7, 3, 1, None, None, 8), tree(1, 3, None, 4, 7, 4, 1, None, None, 8)) == False


def test_random_2():
    assert same_tree(tree(2, 9, 5, 7, None, None, None, 0, 0), tree(2, 7, 9, 0, None, 5, None, 0)) == False


def test_random_3():
    assert same_tree(tree(5, None, 2, None, 8, 3, None, 7), tree(5, None, 2, None, 8, 3, None, 8)) == False


def test_random_4():
    assert same_tree(tree(6, 9, None, 1, None, 6), tree(6, 9, None, 1, None, 6)) == True


def test_random_5():
    assert same_tree(tree(5, 7, 0, 9), tree(5, 7, 0, 9)) == True


def test_random_6():
    assert same_tree(tree(8, 8, 3, None, None, 9, None, None, 0), tree(8, 8, 3, None, None, 9, None, None, 0)) == True


def test_random_7():
    assert same_tree(tree(3, None, 3), tree(3, None, 3)) == True


def test_random_8():
    assert same_tree(tree(9, 8), tree(9, 8)) == True


def test_random_9():
    assert same_tree(tree(7, 9, 2), tree(7, 9, None, 2)) == False


def test_random_10():
    assert same_tree(tree(7, 7, None, 9, 3), tree(7, 7, None, 9, 3)) == True


def test_random_11():
    assert same_tree(tree(1, 6, None, None, 6, None, 3), tree(1, 6, None, None, 6, None, 3)) == True


def test_random_12():
    assert same_tree(tree(0, None, 1, None, 0), tree(0, None, 1, None, 0)) == True


def test_random_13():
    assert same_tree(tree(2, 5, None, None, 3), tree(2, 5, None, None, 3)) == True


def test_random_14():
    assert same_tree(tree(1, 4, 7), tree(1, 4, 8)) == False


def test_random_15():
    assert same_tree(tree(4, 3, 5, None, None, 6, None, None, 8), tree(4, 3, 5, None, None, 6, None, None, 9)) == False


def test_random_16():
    assert same_tree(tree(4, 1, 7, 3), tree(4, 1, 7, 3)) == True


def test_random_17():
    assert same_tree(tree(7, None, 5, None, 6), tree(8, None, 5, None, 6)) == False


def test_random_18():
    assert same_tree(tree(3, 8, 8, 5, 3, None, None, 6, None, None, 8), tree(3, 8, 8, None, None, None, 5, 3, None, 6, None, None, 8)) == False


def test_random_19():
    assert same_tree(tree(8, 5), tree(8, 5)) == True


def test_random_20():
    assert same_tree(tree(6, 8, 4, None, None, 7, None, 6, None, 1), tree(6, 8, 4, None, None, 7, None, 6, None, 1)) == True


def test_random_21():
    assert same_tree(tree(2, None, 4), tree(2, None, 4)) == True


def test_random_22():
    assert same_tree(tree(5, 3, 8, None, 2, None, 6, None, 5), tree(5, 3, 9, None, 2, None, 6, None, 5)) == False


def test_random_23():
    assert same_tree(tree(7, 3, 9, None, 3), tree(7, 3, 3, 9)) == False


def test_random_24():
    assert same_tree(tree(8, 2, 8, 3, None, None, None, None, 7), tree(8, 2, 8, 4, None, None, None, None, 7)) == False


def test_random_25():
    assert same_tree(tree(4, 8, None, 2, None, None, 1, None, 5), tree(4, 1, 8, None, 5, None, 2)) == False


def test_every_call_starts_fresh():
    tests = [test_example, test_other_side, test_other_values, test_both_empty, test_one_empty,
             test_differs_far_down, test_one_node_more, test_other_side_same_value, test_first_is_empty,
             test_one_node, test_other_root, test_first_has_one_node_more, test_gaps_in_the_same_places,
             test_same_order_other_shape, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
