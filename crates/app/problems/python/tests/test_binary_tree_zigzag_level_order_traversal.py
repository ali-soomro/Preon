# Tests for binary_tree_zigzag_level_order_traversal.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from binary_tree_zigzag_level_order_traversal import TreeNode, zigzag_levels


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
    assert plain(zigzag_levels(tree(3, 9, 20, None, None, 15, 7))) == [[3], [20, 9], [15, 7]]


def test_one_node():
    assert plain(zigzag_levels(tree(1))) == [[1]]


def test_empty_tree():
    assert plain(zigzag_levels(None)) == []


def test_with_a_gap():
    assert plain(zigzag_levels(tree(1, 2, 3, 4, None, None, 5))) == [[1], [3, 2], [4, 5]]


def test_four_levels():
    assert plain(zigzag_levels(tree(*range(1, 16)))) == [[1], [3, 2], [4, 5, 6, 7], [15, 14, 13, 12, 11, 10, 9, 8]]


def test_only_left():
    assert plain(zigzag_levels(tree(1, 2, None, 3))) == [[1], [2], [3]]


def test_two_levels():
    assert plain(zigzag_levels(tree(1, 2, 3))) == [[1], [3, 2]]


def test_only_right():
    assert plain(zigzag_levels(tree(1, None, 2, None, 3))) == [[1], [2], [3]]


def test_gap_on_the_level_that_goes_left():
    assert plain(zigzag_levels(tree(1, 2, 3, 4, None, 5, 6, 7, None, None, 8))) == [[1], [3, 2], [4, 5, 6], [8, 7]]


def test_negative_numbers():
    assert plain(zigzag_levels(tree(0, -1, -2, -3, -4))) == [[0], [-2, -1], [-3, -4]]


def test_equal_values():
    assert plain(zigzag_levels(tree(1, 1, 2, 1, 2))) == [[1], [2, 1], [1, 2]]


def test_random_1():
    assert plain(zigzag_levels(tree(-7, 9, -9, None, -1, 10, None, None, None, 5))) == [[-7], [-9, 9], [-1, 10], [5]]


def test_random_2():
    assert plain(zigzag_levels(tree(13, 0, 19, None, None, -4))) == [[13], [19, 0], [-4]]


def test_random_3():
    assert plain(zigzag_levels(tree(20, -9, 7, 0, 2, 2, None, None, None, None, 16, None, None, 1))) == [[20], [7, -9], [0, 2, 2], [16], [1]]


def test_random_4():
    assert plain(zigzag_levels(tree(14, 9, 19, None, None, 9, None, None, 9))) == [[14], [19, 9], [9], [9]]


def test_random_5():
    assert plain(zigzag_levels(tree(-3, 16, None, 14))) == [[-3], [16], [14]]


def test_random_6():
    assert plain(zigzag_levels(tree(1, 7, 12, 20, 0, None, None, -1, None, 17, None, 18, None, None, -2))) == [[1], [12, 7], [20, 0], [17, -1], [18, -2]]


def test_random_7():
    assert plain(zigzag_levels(tree(20, 13, -2, 7, None, None, -9, -1, -6, None, 12, None, 1, None, None, None, 2, None, None, None, 18))) == [[20], [-2, 13], [7, -9], [12, -6, -1], [1, 2], [18]]


def test_random_8():
    assert plain(zigzag_levels(tree(-6, 19, 5, None, 14, 19, None, None, 16, None, None, None, -7, None, 16, -1))) == [[-6], [5, 19], [14, 19], [16], [-7], [16], [-1]]


def test_random_9():
    assert plain(zigzag_levels(tree(12, 0, 10, None, None, 10, 19))) == [[12], [10, 0], [10, 19]]


def test_random_10():
    assert plain(zigzag_levels(tree(2, -9, 1, None, 14, None, -6, 8, None, None, None, None, 8, None, 1))) == [[2], [1, -9], [14, -6], [8], [8], [1]]


def test_random_11():
    assert plain(zigzag_levels(tree(6, -2, -8, None, None, -3, None, 8, -7, 16, 17, None, None, None, None, None, -1))) == [[6], [-8, -2], [-3], [-7, 8], [16, 17], [-1]]


def test_random_12():
    assert plain(zigzag_levels(tree(6, -1, -2, 13, 9, 12, None, None, 15, None, None, 18, -3))) == [[6], [-2, -1], [13, 9, 12], [-3, 18, 15]]


def test_random_13():
    assert plain(zigzag_levels(tree(14, 0, None, 2, None, None, 3, 6))) == [[14], [0], [2], [3], [6]]


def test_random_14():
    assert plain(zigzag_levels(tree(-9, -3, 9, None, 6, None, None, -1, 7, None, -7, 1, None, 10, None, None, 1))) == [[-9], [9, -3], [6], [7, -1], [-7, 1], [1, 10]]


def test_random_15():
    assert plain(zigzag_levels(tree(17, 17, 11, -2, 3, None, 19, None, None, None, None, -2, None, 2, 11, None, 18))) == [[17], [11, 17], [-2, 3, 19], [-2], [2, 11], [18]]


def test_random_16():
    assert plain(zigzag_levels(tree(7, -1, 15, None, None, 4, -6))) == [[7], [15, -1], [4, -6]]


def test_random_17():
    assert plain(zigzag_levels(tree(9, 15, 0, -5, None, 4, None, None, None, 11))) == [[9], [0, 15], [-5, 4], [11]]


def test_random_18():
    assert plain(zigzag_levels(tree(-9, 13, 2, -4, None, 10))) == [[-9], [2, 13], [-4, 10]]


def test_random_19():
    assert plain(zigzag_levels(tree(4, 8, 6, None, 20, 9, None, 7, 2, None, None, -4, -8))) == [[4], [6, 8], [20, 9], [2, 7], [-4, -8]]


def test_random_20():
    assert plain(zigzag_levels(tree(6, -5, None, 4))) == [[6], [-5], [4]]


def test_random_21():
    assert plain(zigzag_levels(tree(1, 2, 14, None, None, 13))) == [[1], [14, 2], [13]]


def test_random_22():
    assert plain(zigzag_levels(tree(16, 10, 18, 18, -4, 4, -7, None, -7, None, None, None, None, 6, None, 17, None, None, 7))) == [[16], [18, 10], [18, -4, 4, -7], [6, -7], [17, 7]]


def test_random_23():
    assert plain(zigzag_levels(tree(16, -1, 17, 12, None, None, -1, None, 12, None, None, 19))) == [[16], [17, -1], [12, -1], [12], [19]]


def test_random_24():
    assert plain(zigzag_levels(tree(4, -4, -1, 5, None, None, -6, -6, None, -4, None, 2, 14, None, None, None, -5, None, None, 5))) == [[4], [-1, -4], [5, -6], [-4, -6], [2, 14], [-5], [5]]


def test_random_25():
    assert plain(zigzag_levels(tree(17, 5, 10))) == [[17], [10, 5]]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_node, test_empty_tree, test_with_a_gap, test_only_left,
             test_two_levels, test_only_right, test_gap_on_the_level_that_goes_left,
             test_negative_numbers, test_equal_values, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
