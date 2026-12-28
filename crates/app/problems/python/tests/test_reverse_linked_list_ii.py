# Tests for reverse_linked_list_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from reverse_linked_list_ii import ListNode, reverse_part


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
    assert values(reverse_part(linked(1, 2, 3, 4, 5), 2, 4)) == [1, 4, 3, 2, 5]


def test_all_of_it():
    assert values(reverse_part(linked(1, 2, 3), 1, 3)) == [3, 2, 1]


def test_from_the_start():
    assert values(reverse_part(linked(1, 2, 3), 1, 2)) == [2, 1, 3]


def test_to_the_end():
    assert values(reverse_part(linked(1, 2, 3), 2, 3)) == [1, 3, 2]


def test_one_node():
    assert values(reverse_part(linked(5), 1, 1)) == [5]


def test_nothing_to_turn():
    assert values(reverse_part(linked(1, 2, 3), 2, 2)) == [1, 2, 3]


def test_two_nodes():
    assert values(reverse_part(linked(3, 5), 1, 2)) == [5, 3]


def test_only_the_last():
    assert values(reverse_part(linked(1, 2, 3), 3, 3)) == [1, 2, 3]


def test_neighbours_in_the_middle():
    assert values(reverse_part(linked(1, 2, 3, 4), 2, 3)) == [1, 3, 2, 4]


def test_equal_values():
    assert values(reverse_part(linked(1, 1, 2, 2), 2, 3)) == [1, 2, 1, 2]


def test_random_1():
    assert values(reverse_part(linked(-7, 5, -16, 14, 17, 12, 15, -7, 1), 6, 9)) == [-7, 5, -16, 14, 17, 1, -7, 15, 12]


def test_random_2():
    assert values(reverse_part(linked(6, -7, -15, 10, 6), 1, 2)) == [-7, 6, -15, 10, 6]


def test_random_3():
    assert values(reverse_part(linked(-19, 14, 9, 17), 1, 4)) == [17, 9, 14, -19]


def test_random_4():
    assert values(reverse_part(linked(20, 14, 3, -8, 12, 14, -18), 7, 7)) == [20, 14, 3, -8, 12, 14, -18]


def test_random_5():
    assert values(reverse_part(linked(-5, 9, 20, -2, 7, 19, 1, 13), 6, 8)) == [-5, 9, 20, -2, 7, 13, 1, 19]


def test_random_6():
    assert values(reverse_part(linked(-20, -8, -11, -4, 18, -5, -14), 1, 6)) == [-5, 18, -4, -11, -8, -20, -14]


def test_random_7():
    assert values(reverse_part(linked(7, -16, 5, 16, 18), 3, 4)) == [7, -16, 16, 5, 18]


def test_random_8():
    assert values(reverse_part(linked(-18, -15, -14), 2, 3)) == [-18, -14, -15]


def test_random_9():
    assert values(reverse_part(linked(7, -6, 0, -3, 6, 6, 3), 2, 4)) == [7, -3, 0, -6, 6, 6, 3]


def test_random_10():
    assert values(reverse_part(linked(-12, -5, 14, -15, -11), 2, 5)) == [-12, -11, -15, 14, -5]


def test_random_11():
    assert values(reverse_part(linked(-6, -17, -7, -7, 3, 16, -1), 5, 6)) == [-6, -17, -7, -7, 16, 3, -1]


def test_random_12():
    assert values(reverse_part(linked(19, 10), 1, 2)) == [10, 19]


def test_random_13():
    assert values(reverse_part(linked(0, -9), 2, 2)) == [0, -9]


def test_random_14():
    assert values(reverse_part(linked(7, -2, -7), 1, 1)) == [7, -2, -7]


def test_random_15():
    assert values(reverse_part(linked(-10, 3, 15), 1, 1)) == [-10, 3, 15]


def test_random_16():
    assert values(reverse_part(linked(12, 11, 15, 12, -12), 3, 4)) == [12, 11, 12, 15, -12]


def test_random_17():
    assert values(reverse_part(linked(-11, -19, -9, 5, 1, -17), 1, 4)) == [5, -9, -19, -11, 1, -17]


def test_random_18():
    assert values(reverse_part(linked(1, 20, -18), 1, 1)) == [1, 20, -18]


def test_random_19():
    assert values(reverse_part(linked(7, 16, -11, 3, -4), 3, 5)) == [7, 16, -4, 3, -11]


def test_random_20():
    assert values(reverse_part(linked(14, -4, 0, -15, 8, -13, -11, -14), 4, 8)) == [14, -4, 0, -14, -11, -13, 8, -15]


def test_random_21():
    assert values(reverse_part(linked(-12, 1, 4, 19, 17, 20, -17), 1, 2)) == [1, -12, 4, 19, 17, 20, -17]


def test_random_22():
    assert values(reverse_part(linked(-11, 17, -16, -16), 3, 3)) == [-11, 17, -16, -16]


def test_random_23():
    assert values(reverse_part(linked(2, -4, -6, 16, -1), 2, 4)) == [2, 16, -6, -4, -1]


def test_random_24():
    assert values(reverse_part(linked(-12, -3, -9, -17), 4, 4)) == [-12, -3, -9, -17]


def test_random_25():
    assert values(reverse_part(linked(9, 16, -5, -2, 13, -1, 2), 7, 7)) == [9, 16, -5, -2, 13, -1, 2]


def test_every_call_starts_fresh():
    tests = [test_example, test_all_of_it, test_from_the_start, test_to_the_end, test_one_node,
             test_nothing_to_turn, test_two_nodes, test_only_the_last, test_neighbours_in_the_middle,
             test_equal_values, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
