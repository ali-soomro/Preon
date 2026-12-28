# Tests for balanced_binary_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from balanced_binary_tree import TreeNode, is_balanced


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
    assert is_balanced(tree(3, 9, 20, None, None, 15, 7)) == True


def test_too_deep_on_one_side():
    assert is_balanced(tree(1, 2, 2, 3, 3, None, None, 4, 4)) == False


def test_empty():
    assert is_balanced(None) == True


def test_only_wrong_further_down():
    assert is_balanced(tree(1, 2, 2, 3, None, None, 3, 4, None, None, 4)) == False


def test_one_node():
    assert is_balanced(tree(1)) == True


def test_problem_deep_on_the_right():
    assert is_balanced(tree(1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8)) == False


def test_problem_deep_on_the_left():
    assert is_balanced(tree(1, 2, 3, 4, None, 5, 6, 7, None, None, None, 8)) == False


def test_ends_differ_by_two():
    assert is_balanced(tree(1, 2, 3, 4, 5, 6, None, 7)) == True


def test_two_nodes():
    assert is_balanced(tree(1, 2)) == True


def test_three_in_a_row():
    assert is_balanced(tree(1, 2, None, 3)) == False


def test_three_in_a_row_on_the_right():
    assert is_balanced(tree(1, None, 2, None, 3)) == False


def test_full():
    assert is_balanced(tree(1, 2, 3, 4, 5, 6, 7)) == True


def test_random_1():
    assert is_balanced(tree(3, 2, None, 4, 3, None, None, 9, 1)) == False


def test_random_2():
    assert is_balanced(tree(0, None, 3, 0, 3)) == False


def test_random_3():
    assert is_balanced(tree(8, None, 8, 2, None, 2)) == False


def test_random_4():
    assert is_balanced(tree(2, None, 5)) == True


def test_random_5():
    assert is_balanced(tree(0, None, 7)) == True


def test_random_6():
    assert is_balanced(tree(0, 8, 0, None, None, 3, 5, None, 7)) == False


def test_random_7():
    assert is_balanced(tree(7, 4, None, 4, 9, None, 3)) == False


def test_random_8():
    assert is_balanced(tree(1, None, 4)) == True


def test_random_9():
    assert is_balanced(tree(0)) == True


def test_random_10():
    assert is_balanced(tree(9, 2, None, 9)) == False


def test_random_11():
    assert is_balanced(tree(3, 7, 0, 5, 1, None, 5, None, None, None, None, 9)) == False


def test_random_12():
    assert is_balanced(tree(4, None, 0)) == True


def test_random_13():
    assert is_balanced(tree(0, None, 0, 1, 2, 3, None, 7, None, None, None, 5)) == False


def test_random_14():
    assert is_balanced(tree(7, 1, None, 3, 0)) == False


def test_random_15():
    assert is_balanced(tree(8, 2, 8, None, 5, 1)) == True


def test_random_16():
    assert is_balanced(tree(9, None, 4, 3, None, 5)) == False


def test_random_17():
    assert is_balanced(tree(5, 9, 6, None, 9, 3)) == True


def test_random_18():
    assert is_balanced(tree(7, None, 0, None, 0)) == False


def test_random_19():
    assert is_balanced(tree(0, None, 0)) == True


def test_random_20():
    assert is_balanced(tree(6)) == True


def test_random_21():
    assert is_balanced(tree(2)) == True


def test_random_22():
    assert is_balanced(tree(0, None, 7, 1, 9, None, 6, 6)) == False


def test_random_23():
    assert is_balanced(tree(9, 2, 2, 5, 9, None, None, 9)) == False


def test_random_24():
    assert is_balanced(tree(1, 5)) == True


def test_random_25():
    assert is_balanced(tree(5, 5, 2, None, 3, 5, 8, None, None, None, None, None, 8)) == True


def test_every_call_starts_fresh():
    tests = [test_example, test_too_deep_on_one_side, test_empty, test_only_wrong_further_down,
             test_one_node, test_problem_deep_on_the_right, test_problem_deep_on_the_left,
             test_ends_differ_by_two, test_two_nodes, test_three_in_a_row,
             test_three_in_a_row_on_the_right, test_full, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
