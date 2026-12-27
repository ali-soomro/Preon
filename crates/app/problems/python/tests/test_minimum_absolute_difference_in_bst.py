# Tests for minimum_absolute_difference_in_bst.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from minimum_absolute_difference_in_bst import TreeNode, smallest_gap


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
    assert smallest_gap(tree(4, 2, 6, 1, 3)) == 1


def test_between_neighbours():
    assert smallest_gap(tree(1, 0, 48, None, None, 12, 49)) == 1


def test_not_directly_connected():
    assert smallest_gap(tree(236, 104, 701, None, 227, None, 911)) == 9


def test_two_nodes():
    assert smallest_gap(tree(5, 1)) == 4


def test_a_bend():
    assert smallest_gap(tree(1, None, 5, 3)) == 2


def test_far_from_the_root():
    assert smallest_gap(tree(50, 20, 90, 10, 48, 60, 99)) == 2


def test_with_a_zero():
    assert smallest_gap(tree(2, 0, 9)) == 2


def test_right_and_then_left():
    assert smallest_gap(tree(10, None, 20, 11)) == 1


def test_two_nodes_right():
    assert smallest_gap(tree(3, None, 10)) == 7


def test_all_the_same_gap():
    assert smallest_gap(tree(20, 10, 30)) == 10


def test_last_two():
    assert smallest_gap(tree(50, 20, 90, None, None, None, 91)) == 1


def test_root_and_the_biggest_on_its_left():
    assert smallest_gap(tree(50, 10, 80, None, 49)) == 1


def test_root_and_the_smallest_on_its_right():
    assert smallest_gap(tree(50, 10, 80, None, None, 53)) == 3


def test_very_far_apart():
    assert smallest_gap(tree(0, None, 1_000_000_000)) == 1_000_000_000


def test_random_1():
    assert smallest_gap(tree(289, 137, None, None, 206, None, 219, None, 262, None, 265)) == 3


def test_random_2():
    assert smallest_gap(tree(27, 17, 29, 10, 21, None, None, 7, None, None, 24)) == 2


def test_random_3():
    assert smallest_gap(tree(5, 2, 78, None, None, 70, None, 17, None, 10, 41)) == 3


def test_random_4():
    assert smallest_gap(tree(33, 0)) == 33


def test_random_5():
    assert smallest_gap(tree(225, 210, 234, 30, None, None, 299, None, 147, None, None, None, 182, 149)) == 2


def test_random_6():
    assert smallest_gap(tree(20, 8, 25, 6, 15, 21, 26, None, None, None, 16)) == 1


def test_random_7():
    assert smallest_gap(tree(12, 3, 22, None, 11, 14)) == 1


def test_random_8():
    assert smallest_gap(tree(18, 1, 19, None, 12, None, None, 5, None, None, 10, 9)) == 1


def test_random_9():
    assert smallest_gap(tree(19, None, 70, 57, 78, None, 68)) == 2


def test_random_10():
    assert smallest_gap(tree(99, 17)) == 82


def test_random_11():
    assert smallest_gap(tree(158, 83, 185, None, None, 162, 283, None, None, 219, None, 196, 239)) == 4


def test_random_12():
    assert smallest_gap(tree(71, 8, 72, None, 42, None, 73, 31, 59, None, 85)) == 1


def test_random_13():
    assert smallest_gap(tree(17, 13, 28, None, None, None, 64, None, 82, None, 86)) == 4


def test_random_14():
    assert smallest_gap(tree(154, 62, 261, 37)) == 25


def test_random_15():
    assert smallest_gap(tree(42, 25, 44, 1, 26, None, 51, None, 5, None, None, None, 67)) == 1


def test_random_16():
    assert smallest_gap(tree(21, None, 94, None, 269, 152, 285, None, 201, None, 290)) == 5


def test_random_17():
    assert smallest_gap(tree(25, 3, None, 0, 19, None, None, 7, None, None, 16)) == 3


def test_random_18():
    assert smallest_gap(tree(0, None, 3)) == 3


def test_random_19():
    assert smallest_gap(tree(10, None, 24, None, 44, None, 62)) == 14


def test_random_20():
    assert smallest_gap(tree(88, 7, None, None, 69, None, 82)) == 6


def test_random_21():
    assert smallest_gap(tree(29, 21, None, 1)) == 8


def test_random_22():
    assert smallest_gap(tree(20, 3)) == 17


def test_random_23():
    assert smallest_gap(tree(251, 23, None, None, 127)) == 104


def test_random_24():
    assert smallest_gap(tree(7, None, 29, 18)) == 11


def test_random_25():
    assert smallest_gap(tree(33, None, 94, None, 248)) == 61


def test_every_call_starts_fresh():
    tests = [test_example, test_between_neighbours, test_not_directly_connected, test_two_nodes,
             test_a_bend, test_far_from_the_root, test_with_a_zero, test_right_and_then_left,
             test_two_nodes_right, test_all_the_same_gap, test_last_two,
             test_root_and_the_biggest_on_its_left, test_root_and_the_smallest_on_its_right,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
