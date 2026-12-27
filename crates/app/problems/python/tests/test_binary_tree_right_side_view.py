# Tests for binary_tree_right_side_view.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from binary_tree_right_side_view import TreeNode, right_view


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(right_view(tree(1, 2, 3, None, 5, None, 4))) == [1, 3, 4]


def test_left_is_deeper():
    assert plain(right_view(tree(1, 2, 3, 4))) == [1, 3, 4]


def test_only_right():
    assert plain(right_view(tree(1, None, 3))) == [1, 3]


def test_empty():
    assert plain(right_view(None)) == []


def test_only_left():
    assert plain(right_view(tree(1, 2, None, 3))) == [1, 2, 3]


def test_deepest_is_on_the_left():
    assert plain(right_view(tree(1, 2, 0, 4, 5, None, None, 6))) == [1, 0, 5, 6]


def test_one_node():
    assert plain(right_view(tree(4))) == [4]


def test_full():
    assert plain(right_view(tree(1, 2, 3, 4, 5, 6, 7))) == [1, 3, 7]


def test_equal_values():
    assert plain(right_view(tree(1, 1, 1, 1))) == [1, 1, 1]


def test_last_of_the_left_side():
    assert plain(right_view(tree(1, 2, 3, 4, 5))) == [1, 3, 5]


def test_negative_numbers():
    assert plain(right_view(tree(-1, -2, -3))) == [-1, -3]


def test_random_1():
    assert plain(right_view(tree(10, -4, -4, 16))) == [10, -4, 16]


def test_random_2():
    assert plain(right_view(tree(16, 13, -5, -6, 5, 15, None, None, None, 4, None, None, None, None, 3))) == [16, -5, 15, 4, 3]


def test_random_3():
    assert plain(right_view(tree(12, 19, 14, None, -6, None, None, 10, 4, None, None, None, 6))) == [12, 14, -6, 4, 6]


def test_random_4():
    assert plain(right_view(tree(8, 20, 17, None, 2, -7, None, 10, -3, -5, None, None, None, 17, None, None, -8))) == [8, 17, -7, -5, -8]


def test_random_5():
    assert plain(right_view(tree(8, None, 17, -6, -3, 18))) == [8, 17, -3, 18]


def test_random_6():
    assert plain(right_view(tree(14, -8))) == [14, -8]


def test_random_7():
    assert plain(right_view(tree(5, -4, None, -7, 17, None, 1, 18, 0, None, None, 12))) == [5, -4, 17, 0, 12]


def test_random_8():
    assert plain(right_view(tree(13, -8, -1, None, 0, -9, None, None, 14, None, 9, None, None, -7))) == [13, -1, -9, 9, -7]


def test_random_9():
    assert plain(right_view(tree(16, 17, 18, -5, None, None, 16, None, -4))) == [16, 18, 16, -4]


def test_random_10():
    assert plain(right_view(tree(7, -5, -1, -9, None, None, None, 16))) == [7, -1, -9, 16]


def test_random_11():
    assert plain(right_view(tree(5, 6, -1, 17, -4, 8))) == [5, -1, 8]


def test_random_12():
    assert plain(right_view(tree(1, 13, 8, -4, -3, 3, None, None, None, None, 19, None, 13, None, None, 2, 9, 3))) == [1, 8, 3, 13, 9, 3]


def test_random_13():
    assert plain(right_view(tree(3, None, 13, None, 13))) == [3, 13, 13]


def test_random_14():
    assert plain(right_view(tree(-6, 8, 16, 11, 20))) == [-6, 16, 20]


def test_random_15():
    assert plain(right_view(tree(10, 20, 13, None, -1, 2, 6, 4, 15, None, None, 1, None, -4, None, -8))) == [10, 13, 6, 1, -8]


def test_random_16():
    assert plain(right_view(tree(16, 13, 4, -6, 1, -6))) == [16, 4, -6]


def test_random_17():
    assert plain(right_view(tree(13, 19, 8, None, None, 5, None, 15, -1, -8, 16, None, None, None, None, None, 19, 18, 20))) == [13, 8, 5, -1, 16, 19, 20]


def test_random_18():
    assert plain(right_view(tree(17, 12, 10))) == [17, 10]


def test_random_19():
    assert plain(right_view(tree(8, 7, None, 9))) == [8, 7, 9]


def test_random_20():
    assert plain(right_view(tree(-6, None, 3, 0, -8, 15, 2, None, -8, None, None, None, None, -6, -9, None, 0))) == [-6, 3, -8, -8, -9, 0]


def test_random_21():
    assert plain(right_view(tree(-5, -4))) == [-5, -4]


def test_random_22():
    assert plain(right_view(tree(-7, 0, 18, None, 18, None, 3, -9, None, None, 1, None, None, 20, None, None, -5))) == [-7, 18, 3, 1, 20, -5]


def test_random_23():
    assert plain(right_view(tree(2, 15))) == [2, 15]


def test_random_24():
    assert plain(right_view(tree(6, -6, None, 5, 17, None, -9))) == [6, -6, 17, -9]


def test_random_25():
    assert plain(right_view(tree(4, -1, 14, None, 11))) == [4, 14, 11]


def test_every_call_starts_fresh():
    tests = [test_example, test_left_is_deeper, test_only_right, test_empty, test_only_left,
             test_deepest_is_on_the_left, test_one_node, test_full, test_equal_values,
             test_last_of_the_left_side, test_negative_numbers, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
