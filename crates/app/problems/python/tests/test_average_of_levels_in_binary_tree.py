# Tests for average_of_levels_in_binary_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from average_of_levels_in_binary_tree import TreeNode, averages


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def rounded(answer):
    # Tiny differences from rounding are fine.
    return [round(number, 5) for number in answer]


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(rounded(averages(tree(3, 9, 20, None, None, 15, 7)))) == [3, 14.5, 11]


def test_lower_level_on_the_left():
    assert plain(rounded(averages(tree(3, 9, 20, 15, 7)))) == [3, 14.5, 11]


def test_one_node():
    assert plain(rounded(averages(tree(5)))) == [5]


def test_negative_numbers():
    assert plain(rounded(averages(tree(0, -1, -2)))) == [0, -1.5]


def test_one_per_level():
    assert plain(rounded(averages(tree(1, 2, None, 3)))) == [1, 2, 3]


def test_three_on_a_level():
    assert plain(rounded(averages(tree(1, 2, 3, 4, 5, None, 9)))) == [1, 2.5, 6]


def test_with_a_zero():
    assert plain(rounded(averages(tree(1, 0, 4)))) == [1, 2]


def test_four_on_a_level():
    assert plain(rounded(averages(tree(0, 1, 2, 3, 3, 3, 4)))) == [0, 1.5, 3.25]


def test_two_nodes():
    assert plain(rounded(averages(tree(4, 8)))) == [4, 8]


def test_adds_up_to_zero():
    assert plain(rounded(averages(tree(1, -5, 5)))) == [1, 0]


def test_sum_is_too_big_for_an_int():
    assert plain(rounded(averages(tree(1, 2_147_483_647, 2_147_483_647)))) == [1, 2_147_483_647]


def test_between_two_negative_numbers():
    assert plain(rounded(averages(tree(-3, -4, -7)))) == [-3, -5.5]


def test_gap_doesnt_count():
    assert plain(rounded(averages(tree(1, 2, 3, 4, None, None, 6)))) == [1, 2.5, 5]


def test_random_1():
    assert plain(rounded(averages(tree(16, 15, None, 3, -1, 15, -7, -6, 13, None, -4)))) == [16.0, 15.0, 1.0, 3.75, -4.0]


def test_random_2():
    assert plain(rounded(averages(tree(15, 15)))) == [15.0, 15.0]


def test_random_3():
    assert plain(rounded(averages(tree(8, -1, 20, None, None, -7, 9)))) == [8.0, 9.5, 1.0]


def test_random_4():
    assert plain(rounded(averages(tree(14, 12)))) == [14.0, 12.0]


def test_random_5():
    assert plain(rounded(averages(tree(-2, -4, 8, None, None, 1, -9, None, None, None, 0)))) == [-2.0, 2.0, -4.0, 0.0]


def test_random_6():
    assert plain(rounded(averages(tree(-3, -7, 20, None, None, 0, 6, None, 2)))) == [-3.0, 6.5, 3.0, 2.0]


def test_random_7():
    assert plain(rounded(averages(tree(15, None, 11, None, 17, None, 19, 12)))) == [15.0, 11.0, 17.0, 19.0, 12.0]


def test_random_8():
    assert plain(rounded(averages(tree(-7, -4, 10, None, None, None, 3, 19, 9)))) == [-7.0, 3.0, 3.0, 14.0]


def test_random_9():
    assert plain(rounded(averages(tree(-8, 7, -2, 13, -6, None, 8, None, None, -2, None, None, None, 12, None, 19, 7)))) == [-8.0, 2.5, 5.0, -2.0, 12.0, 13.0]


def test_random_10():
    assert plain(rounded(averages(tree(-3, 7, None, 3, None, -4)))) == [-3.0, 7.0, 3.0, -4.0]


def test_random_11():
    assert plain(rounded(averages(tree(8, 19, -9)))) == [8.0, 5.0]


def test_random_12():
    assert plain(rounded(averages(tree(6, -7, None, None, 8)))) == [6.0, -7.0, 8.0]


def test_random_13():
    assert plain(rounded(averages(tree(19, 15, 1, 12, None, -3, None, None, None, 14, -1, 16, 6)))) == [19.0, 8.0, 4.5, 6.5, 11.0]


def test_random_14():
    assert plain(rounded(averages(tree(16, -8, 5, 13, 20, None, None, None, 2, None, None, None, 18, None, 9)))) == [16.0, -1.5, 16.5, 2.0, 18.0, 9.0]


def test_random_15():
    assert plain(rounded(averages(tree(6, None, 3, None, 18)))) == [6.0, 3.0, 18.0]


def test_random_16():
    assert plain(rounded(averages(tree(-4, 12, None, 9, None, None, 7, 5, None, None, -2)))) == [-4.0, 12.0, 9.0, 7.0, 5.0, -2.0]


def test_random_17():
    assert plain(rounded(averages(tree(-7, None, -1, -4)))) == [-7.0, -1.0, -4.0]


def test_random_18():
    assert plain(rounded(averages(tree(19, 12)))) == [19.0, 12.0]


def test_random_19():
    assert plain(rounded(averages(tree(7, 11, None, None, 6)))) == [7.0, 11.0, 6.0]


def test_random_20():
    assert plain(rounded(averages(tree(-5, -4)))) == [-5.0, -4.0]


def test_random_21():
    assert plain(rounded(averages(tree(-2, 2, -9)))) == [-2.0, -3.5]


def test_random_22():
    assert plain(rounded(averages(tree(7, -3, 9, -5, None, None, 2)))) == [7.0, 3.0, -1.5]


def test_random_23():
    assert plain(rounded(averages(tree(13, None, 5, None, 14, 3)))) == [13.0, 5.0, 14.0, 3.0]


def test_random_24():
    assert plain(rounded(averages(tree(18, 7, -7, None, None, -3, None, -3, 0, None, None, None, -4)))) == [18.0, 0.0, -3.0, -1.5, -4.0]


def test_random_25():
    assert plain(rounded(averages(tree(-2, -1, None, 2, 17, None, None, None, 0, -3, -2, 12, None, None, 3, None, 3)))) == [-2.0, -1.0, 9.5, 0.0, -2.5, 7.5, 3.0]


def test_every_call_starts_fresh():
    tests = [test_example, test_lower_level_on_the_left, test_one_node, test_negative_numbers,
             test_one_per_level, test_three_on_a_level, test_with_a_zero, test_four_on_a_level,
             test_two_nodes, test_adds_up_to_zero, test_sum_is_too_big_for_an_int,
             test_between_two_negative_numbers, test_gap_doesnt_count, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
