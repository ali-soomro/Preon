# Tests for symmetric_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from symmetric_tree import TreeNode, is_symmetric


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
    assert is_symmetric(tree(1, 2, 2, 3, 4, 4, 3)) == True


def test_leaning_the_same_way():
    assert is_symmetric(tree(1, 2, 2, None, 3, None, 3)) == False


def test_one_node():
    assert is_symmetric(tree(1)) == True


def test_different_values():
    assert is_symmetric(tree(1, 2, 3)) == False


def test_one_side_only():
    assert is_symmetric(tree(1, 2)) == False


def test_copied_instead_of_mirrored():
    assert is_symmetric(tree(1, 2, 2, 3, 4, 3, 4)) == False


def test_gaps_that_match():
    assert is_symmetric(tree(1, 2, 2, 3, None, None, 3)) == True


def test_both_lean_left():
    assert is_symmetric(tree(1, 2, 2, 2, None, 2)) == False


def test_three_equal_nodes():
    assert is_symmetric(tree(1, 1, 1)) == True


def test_right_side_only():
    assert is_symmetric(tree(1, None, 1)) == False


def test_gaps_on_the_outside():
    assert is_symmetric(tree(1, 2, 2, None, 3, 3)) == True


def test_same_values_other_shape():
    assert is_symmetric(tree(1, 2, 2, 3, None, 3)) == False


def test_differs_far_down():
    assert is_symmetric(tree(1, 2, 2, 3, 4, 4, 3, 5, None, None, None, None, None, None, 6)) == False


def test_matches_far_down():
    assert is_symmetric(tree(1, 2, 2, 3, 4, 4, 3, 5, None, None, None, None, None, None, 5)) == True


def test_random_1():
    assert is_symmetric(tree(2, 4, 4, None, 1, 1, None, 4, 3, 3, 4)) == True


def test_random_2():
    assert is_symmetric(tree(1, 1, 1, 4, None, None, 1, 2, None, None, 2)) == False


def test_random_3():
    assert is_symmetric(tree(2, 1, 1, 2, 1, 1, 2, 4, None, 4, 3, 3, 4, None, 4)) == True


def test_random_4():
    assert is_symmetric(tree(2, 1, 1, 2, 1, 1, 2, 4, 3, None, 4, 4, None, 3, 3)) == False


def test_random_5():
    assert is_symmetric(tree(1, 3, 3)) == True


def test_random_6():
    assert is_symmetric(tree(4, 2, 2, 1, 3, None, 1)) == False


def test_random_7():
    assert is_symmetric(tree(2, 2, 2, 2, None, None, 3, 4, 1, 1, 4)) == False


def test_random_8():
    assert is_symmetric(tree(2, 2, 2)) == True


def test_random_9():
    assert is_symmetric(tree(1, 1, 1, 3, 3, 2, 3, None, 3, 4, None, None, 4, 3)) == False


def test_random_10():
    assert is_symmetric(tree(4, 3, 3)) == True


def test_random_11():
    assert is_symmetric(tree(1, 4, 4, 4, 4, 4, 4, 2, 4, None, 2, 2, None, 1, 2)) == False


def test_random_12():
    assert is_symmetric(tree(4, 4, 4, 3, 1, 1, 3, 3, 1, 4, 4, 4, 4, 1)) == False


def test_random_13():
    assert is_symmetric(tree(1, 1, 1, 1, None, None, 1, 2, 2, 2, 2)) == True


def test_random_14():
    assert is_symmetric(tree(4, 4, 4, 4, 4, 4, None, 2, 1, 1, 2)) == False


def test_random_15():
    assert is_symmetric(tree(1, 1, 1, None, 4, 4, None, 4, None, None, 4)) == True


def test_random_16():
    assert is_symmetric(tree(4, 3, 3, 3, 1, 1, 3, 1, 4, None, None, None, None, 4, 1)) == True


def test_random_17():
    assert is_symmetric(tree(4, 1, 1)) == True


def test_random_18():
    assert is_symmetric(tree(2, 2, 2, None, 3, 3, None, 4, None, None, 4)) == True


def test_random_19():
    assert is_symmetric(tree(2, 3, 2, None, 1, 1, None, None, 3, 3)) == False


def test_random_20():
    assert is_symmetric(tree(2, 2, 2, None, 1, 1, None, 4, 1, None, 4)) == False


def test_random_21():
    assert is_symmetric(tree(2, 3, 3, 3, 2, 2, 3, 3, None, 3, 4, 4, 3, None, 4)) == False


def test_random_22():
    assert is_symmetric(tree(3, 4, 4, None, 3, 3)) == True


def test_random_23():
    assert is_symmetric(tree(1, 1, 1, None, 4, 4, None, 2, None, None, 2)) == True


def test_random_24():
    assert is_symmetric(tree(2, 4, 4, 3, 4, 3, 3, 3, 4, 3, 4, 4, 3, 4, 3)) == False


def test_random_25():
    assert is_symmetric(tree(3, 1, 1, 1, 3, 3)) == False


def test_every_call_starts_fresh():
    tests = [test_example, test_leaning_the_same_way, test_one_node, test_different_values,
             test_one_side_only, test_copied_instead_of_mirrored, test_gaps_that_match,
             test_both_lean_left, test_three_equal_nodes, test_right_side_only,
             test_gaps_on_the_outside, test_same_values_other_shape, test_differs_far_down,
             test_matches_far_down, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
