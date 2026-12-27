# Tests for reverse_nodes_in_k_group.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from reverse_nodes_in_k_group import ListNode, reverse_groups


def linked(*items):
    """linked(1, 2) makes 1 -> 2."""
    head = None
    for item in reversed(items):
        head = ListNode(item, head)
    return head


def values(node):
    """The values of a linked list, as an ordinary list."""
    found = []
    while node:
        found.append(node.val)
        assert len(found) <= 100_000, "the list goes round in a loop"
        node = node.next
    return found


def test_example():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5), 2)) == [2, 1, 4, 3, 5]


def test_two_left_over():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5), 3)) == [3, 2, 1, 4, 5]


def test_nothing_left_over():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5, 6), 3)) == [3, 2, 1, 6, 5, 4]


def test_groups_of_one():
    assert values(reverse_groups(linked(1, 2, 3), 1)) == [1, 2, 3]


def test_one_group():
    assert values(reverse_groups(linked(1, 2, 3), 3)) == [3, 2, 1]


def test_three_groups():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5, 6), 2)) == [2, 1, 4, 3, 6, 5]


def test_nodes_move_instead_of_values():
    head = linked(1, 2)
    second = head.next
    assert reverse_groups(head, 2) is second


def test_one_node():
    assert values(reverse_groups(linked(8), 1)) == [8]


def test_one_left_over():
    assert values(reverse_groups(linked(1, 2, 3, 4), 3)) == [3, 2, 1, 4]


def test_almost_two_groups():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5, 6, 7), 4)) == [4, 3, 2, 1, 5, 6, 7]


def test_equal_values():
    assert values(reverse_groups(linked(1, 1, 2, 1, 1, 2), 3)) == [2, 1, 1, 2, 1, 1]


def test_many_groups():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12), 4)) == [4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9]


def test_random_1():
    assert values(reverse_groups(linked(17, 10, 12, -6, 16, -2, -18, -5, 17, 11), 1)) == [17, 10, 12, -6, 16, -2, -18, -5, 17, 11]


def test_random_2():
    assert values(reverse_groups(linked(-16, 19, -19, 9, 2), 5)) == [2, 9, -19, 19, -16]


def test_random_3():
    assert values(reverse_groups(linked(-10, -11, -9), 3)) == [-9, -11, -10]


def test_random_4():
    assert values(reverse_groups(linked(-10, -10, -12, 13, -18, -20, -10, 15), 4)) == [13, -12, -10, -10, 15, -10, -20, -18]


def test_random_5():
    assert values(reverse_groups(linked(20, -1, 8, 6, 7, -7, -7, -18, 7), 2)) == [-1, 20, 6, 8, -7, 7, -18, -7, 7]


def test_random_6():
    assert values(reverse_groups(linked(18, 7, 5, 10, 4, -10, 18, -5), 4)) == [10, 5, 7, 18, -5, 18, -10, 4]


def test_random_7():
    assert values(reverse_groups(linked(2, 14, 13, -8), 4)) == [-8, 13, 14, 2]


def test_random_8():
    assert values(reverse_groups(linked(-12, -6, 14, 8, 17, 11, 7), 2)) == [-6, -12, 8, 14, 11, 17, 7]


def test_random_9():
    assert values(reverse_groups(linked(-10, -7, -3, -15, -8, 7, 9, 10), 3)) == [-3, -7, -10, 7, -8, -15, 9, 10]


def test_random_10():
    assert values(reverse_groups(linked(-17, -13, -11), 3)) == [-11, -13, -17]


def test_random_11():
    assert values(reverse_groups(linked(12, -16, 6, -12, -16), 4)) == [-12, 6, -16, 12, -16]


def test_random_12():
    assert values(reverse_groups(linked(1, -19, -14, 14, 2, -10, 11), 1)) == [1, -19, -14, 14, 2, -10, 11]


def test_random_13():
    assert values(reverse_groups(linked(-6, -9, 2, -16), 4)) == [-16, 2, -9, -6]


def test_random_14():
    assert values(reverse_groups(linked(9, 2), 2)) == [2, 9]


def test_random_15():
    assert values(reverse_groups(linked(-5, -3, 16, -17, 14, 17, 11), 5)) == [14, -17, 16, -3, -5, 17, 11]


def test_random_16():
    assert values(reverse_groups(linked(-18, 6, -11, -19, -15, 6, 9, 8, -16), 2)) == [6, -18, -19, -11, 6, -15, 8, 9, -16]


def test_random_17():
    assert values(reverse_groups(linked(6, -1, -7, 3), 4)) == [3, -7, -1, 6]


def test_random_18():
    assert values(reverse_groups(linked(-12, -3), 1)) == [-12, -3]


def test_random_19():
    assert values(reverse_groups(linked(15, -2, 18, 6, -7, 9), 1)) == [15, -2, 18, 6, -7, 9]


def test_random_20():
    assert values(reverse_groups(linked(5, 4, -4, -2, 5, -2, 16, 13, 17, 0), 2)) == [4, 5, -2, -4, -2, 5, 13, 16, 0, 17]


def test_random_21():
    assert values(reverse_groups(linked(-5, 6, -7, 1, -9), 3)) == [-7, 6, -5, 1, -9]


def test_random_22():
    assert values(reverse_groups(linked(11, 19, -8, -8, 17, 2, -12), 4)) == [-8, -8, 19, 11, 17, 2, -12]


def test_random_23():
    assert values(reverse_groups(linked(-17, -16, -15), 1)) == [-17, -16, -15]


def test_random_24():
    assert values(reverse_groups(linked(0, 4, 18, -14), 1)) == [0, 4, 18, -14]


def test_random_25():
    assert values(reverse_groups(linked(19, 3, -12, 17), 3)) == [-12, 3, 19, 17]


def test_every_call_starts_fresh():
    tests = [test_example, test_two_left_over, test_nothing_left_over, test_groups_of_one,
             test_one_group, test_three_groups, test_nodes_move_instead_of_values, test_one_node,
             test_one_left_over, test_almost_two_groups, test_equal_values, test_many_groups,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
