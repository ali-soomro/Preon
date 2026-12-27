# Tests for remove_nth_node_from_end_of_list.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from remove_nth_node_from_end_of_list import ListNode, remove_from_end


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
    assert values(remove_from_end(linked(1, 2, 3, 4, 5), 2)) == [1, 2, 3, 5]


def test_the_first():
    assert values(remove_from_end(linked(1, 2), 2)) == [2]


def test_the_last():
    assert values(remove_from_end(linked(1, 2), 1)) == [1]


def test_the_middle():
    assert values(remove_from_end(linked(1, 2, 3), 2)) == [1, 3]


def test_until_nothing_is_left():
    head = remove_from_end(linked(1, 2), 1)
    assert values(head) == [1]
    assert remove_from_end(head, 1) is None


def test_the_first_of_many():
    assert values(remove_from_end(linked(1, 2, 3, 4, 5), 5)) == [2, 3, 4, 5]


def test_the_last_of_many():
    assert values(remove_from_end(linked(1, 2, 3, 4, 5), 1)) == [1, 2, 3, 4]


def test_second_of_many():
    assert values(remove_from_end(linked(1, 2, 3, 4, 5), 4)) == [1, 3, 4, 5]


def test_equal_values():
    assert values(remove_from_end(linked(7, 7, 8, 7), 2)) == [7, 7, 7]


def test_random_1():
    assert values(remove_from_end(linked(5, 16), 2)) == [16]


def test_random_2():
    assert values(remove_from_end(linked(1, -8, 15, -1, -11, 16, -19, -3), 6)) == [1, -8, -1, -11, 16, -19, -3]


def test_random_3():
    assert values(remove_from_end(linked(15, 1, 18, -17, 9, 6, 19), 6)) == [15, 18, -17, 9, 6, 19]


def test_random_4():
    assert values(remove_from_end(linked(12, -3), 1)) == [12]


def test_random_5():
    assert values(remove_from_end(linked(-6, -19, 15, 18, 10, -7, 6), 2)) == [-6, -19, 15, 18, 10, 6]


def test_random_6():
    assert values(remove_from_end(linked(20, 10, 17, -9, 6, 12, 10, -6, -9), 5)) == [20, 10, 17, -9, 12, 10, -6, -9]


def test_random_7():
    assert values(remove_from_end(linked(12, 3, 17, 2), 3)) == [12, 17, 2]


def test_random_8():
    assert values(remove_from_end(linked(-3, 4, 19, -4, 2), 1)) == [-3, 4, 19, -4]


def test_random_9():
    assert values(remove_from_end(linked(18, 20, -15), 1)) == [18, 20]


def test_random_10():
    assert values(remove_from_end(linked(10, 13, -10, 17), 4)) == [13, -10, 17]


def test_random_11():
    assert values(remove_from_end(linked(-8, 15, -12, -19, 14, 14, -15), 6)) == [-8, -12, -19, 14, 14, -15]


def test_random_12():
    assert values(remove_from_end(linked(19, 0, 3, -6, -2, 14, -19, -20, 11), 3)) == [19, 0, 3, -6, -2, 14, -20, 11]


def test_random_13():
    assert values(remove_from_end(linked(9, 6, -13, 20), 4)) == [6, -13, 20]


def test_random_14():
    assert values(remove_from_end(linked(5, -2, 1, -11, -10), 4)) == [5, 1, -11, -10]


def test_random_15():
    assert values(remove_from_end(linked(10, -9, 19, 16, -15, 10, -19, 11, 3), 2)) == [10, -9, 19, 16, -15, 10, -19, 3]


def test_random_16():
    assert values(remove_from_end(linked(-3, 8, -20), 2)) == [-3, -20]


def test_random_17():
    assert values(remove_from_end(linked(-1, 4, -12, -6, -4, -6, 18), 4)) == [-1, 4, -12, -4, -6, 18]


def test_random_18():
    assert values(remove_from_end(linked(-14, 0), 1)) == [-14]


def test_random_19():
    assert values(remove_from_end(linked(13, 1, -19, 19, 13), 2)) == [13, 1, -19, 13]


def test_random_20():
    assert values(remove_from_end(linked(-4, -14), 2)) == [-14]


def test_random_21():
    assert values(remove_from_end(linked(-20, -15, 4, -13, 13), 3)) == [-20, -15, -13, 13]


def test_random_22():
    assert values(remove_from_end(linked(-12, 19, 16, -5, 7, -15, -5), 5)) == [-12, 19, -5, 7, -15, -5]


def test_random_23():
    assert values(remove_from_end(linked(-18, 19, -8, -8, 11, -12, 20, -4), 7)) == [-18, -8, -8, 11, -12, 20, -4]


def test_random_24():
    assert values(remove_from_end(linked(4, 9, -19, -2, -13), 2)) == [4, 9, -19, -13]


def test_random_25():
    assert values(remove_from_end(linked(20, 17, 1, 3, 8, 4, -1, -3), 8)) == [17, 1, 3, 8, 4, -1, -3]


def test_every_call_starts_fresh():
    tests = [test_example, test_the_first, test_the_last, test_the_middle, test_until_nothing_is_left,
             test_the_first_of_many, test_the_last_of_many, test_second_of_many, test_equal_values,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
