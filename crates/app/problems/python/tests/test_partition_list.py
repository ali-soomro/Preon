# Tests for partition_list.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from partition_list import ListNode, partition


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
    assert values(partition(linked(1, 4, 3, 2, 5, 2), 3)) == [1, 2, 2, 4, 3, 5]


def test_two_nodes():
    assert values(partition(linked(2, 1), 2)) == [1, 2]


def test_equal_isnt_smaller():
    assert values(partition(linked(3, 1, 3), 3)) == [1, 3, 3]


def test_order_is_kept():
    assert values(partition(linked(5, 1, 4, 0), 3)) == [1, 0, 5, 4]


def test_all_smaller():
    assert values(partition(linked(2, 1), 9)) == [2, 1]


def test_none_smaller():
    assert values(partition(linked(6, 5), 1)) == [6, 5]


def test_one_node():
    assert values(partition(linked(1), 0)) == [1]


def test_already_in_place():
    assert values(partition(linked(1, 2, 5, 4), 3)) == [1, 2, 5, 4]


def test_last_one_is_smaller():
    assert values(partition(linked(5, 6, 7, 1), 3)) == [1, 5, 6, 7]


def test_all_equal_to_x():
    assert values(partition(linked(3, 3), 3)) == [3, 3]


def test_negative_x():
    assert values(partition(linked(0, -5, -2, -3), -2)) == [-5, -3, 0, -2]


def test_random_1():
    assert values(partition(linked(1, -7, -9, 9, -5, -6, 6), 7)) == [1, -7, -9, -5, -6, 6, 9]


def test_random_2():
    assert values(partition(linked(4, 9, 4, -2, 9, 9, 2, 6, 3), -1)) == [-2, 4, 9, 4, 9, 9, 2, 6, 3]


def test_random_3():
    assert values(partition(linked(-9, -7, -1, -1, 2, -1, 2, -1, 8), -5)) == [-9, -7, -1, -1, 2, -1, 2, -1, 8]


def test_random_4():
    assert values(partition(linked(-4, -1, 4, -9, 4, -3, -9, 3), -4)) == [-9, -9, -4, -1, 4, 4, -3, 3]


def test_random_5():
    assert values(partition(linked(3, 0, -4, 4, 5), -5)) == [3, 0, -4, 4, 5]


def test_random_6():
    assert values(partition(linked(3, -6, -5, 9), 3)) == [-6, -5, 3, 9]


def test_random_7():
    assert values(partition(linked(0, 1, 9, 6, -2, 6, -9, 4), 0)) == [-2, -9, 0, 1, 9, 6, 6, 4]


def test_random_8():
    assert values(partition(linked(1, -5, 2, 4, 2, -5, 9), -3)) == [-5, -5, 1, 2, 4, 2, 9]


def test_random_9():
    assert values(partition(linked(9, 1, -3, 0, -5, 6, -6, 5, 7), 4)) == [1, -3, 0, -5, -6, 9, 6, 5, 7]


def test_random_10():
    assert values(partition(linked(4, 5, 2), -3)) == [4, 5, 2]


def test_random_11():
    assert values(partition(linked(-4, -4, -4, -6, 6, -1, 2), -1)) == [-4, -4, -4, -6, 6, -1, 2]


def test_random_12():
    assert values(partition(linked(-6, 4, 2, 9, -2, 0, 7, -9, 9), 7)) == [-6, 4, 2, -2, 0, -9, 9, 7, 9]


def test_random_13():
    assert values(partition(linked(-7, 7, -7, 7), 7)) == [-7, -7, 7, 7]


def test_random_14():
    assert values(partition(linked(8, -2), -6)) == [8, -2]


def test_random_15():
    assert values(partition(linked(5, -9, 1), 4)) == [-9, 1, 5]


def test_random_16():
    assert values(partition(linked(0, 2, -6, -9), 5)) == [0, 2, -6, -9]


def test_random_17():
    assert values(partition(linked(6, 0, -3), 4)) == [0, -3, 6]


def test_random_18():
    assert values(partition(linked(-3, -9, 1, -8, 8), 1)) == [-3, -9, -8, 1, 8]


def test_random_19():
    assert values(partition(linked(1, -8, 8, 1), 4)) == [1, -8, 1, 8]


def test_random_20():
    assert values(partition(linked(-4, 6, 2), 0)) == [-4, 6, 2]


def test_random_21():
    assert values(partition(linked(-6, 6, 3, 5, 4, 8, 1, 4), 4)) == [-6, 3, 1, 6, 5, 4, 8, 4]


def test_random_22():
    assert values(partition(linked(-8, 8, -2), 4)) == [-8, -2, 8]


def test_random_23():
    assert values(partition(linked(-7, -1, 8, 3, 7, 6, -6), -4)) == [-7, -6, -1, 8, 3, 7, 6]


def test_random_24():
    assert values(partition(linked(4, -5, 4, -3, 0, 4, 6, -1, 2), -5)) == [4, -5, 4, -3, 0, 4, 6, -1, 2]


def test_random_25():
    assert values(partition(linked(9, 0, 6, -4, 9), -5)) == [9, 0, 6, -4, 9]


def test_every_call_starts_fresh():
    tests = [test_example, test_two_nodes, test_equal_isnt_smaller, test_order_is_kept,
             test_all_smaller, test_none_smaller, test_one_node, test_already_in_place,
             test_last_one_is_smaller, test_all_equal_to_x, test_negative_x, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
