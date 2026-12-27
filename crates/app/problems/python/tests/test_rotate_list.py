# Tests for rotate_list.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from rotate_list import ListNode, rotate_list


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
    assert values(rotate_list(linked(1, 2, 3, 4, 5), 2)) == [4, 5, 1, 2, 3]


def test_more_than_the_length():
    assert values(rotate_list(linked(0, 1, 2), 4)) == [2, 0, 1]


def test_not_at_all():
    assert values(rotate_list(linked(1, 2, 3), 0)) == [1, 2, 3]


def test_full_circle():
    assert values(rotate_list(linked(1, 2), 2)) == [1, 2]


def test_one_node():
    assert values(rotate_list(linked(1), 99)) == [1]


def test_very_far():
    assert values(rotate_list(linked(1, 2, 3), 2_000_000_000)) == [2, 3, 1]


def test_empty_or_not():
    assert rotate_list(None, 3) is None
    assert values(rotate_list(linked(1, 2), 1)) == [2, 1]


def test_all_but_one():
    assert values(rotate_list(linked(1, 2, 3, 4), 3)) == [2, 3, 4, 1]


def test_several_full_circles():
    assert values(rotate_list(linked(1, 2, 3), 9)) == [1, 2, 3]


def test_one_more_than_the_length():
    assert values(rotate_list(linked(1, 2, 3), 4)) == [3, 1, 2]


def test_biggest_possible_number():
    assert values(rotate_list(linked(1, 2), 2_147_483_647)) == [2, 1]


def test_equal_values():
    assert values(rotate_list(linked(1, 1, 2), 1)) == [2, 1, 1]


def test_random_1():
    assert values(rotate_list(linked(16, -18, -6, -3), 16)) == [16, -18, -6, -3]


def test_random_2():
    assert values(rotate_list(linked(-2, 19, 4, 19, -9), 9)) == [19, 4, 19, -9, -2]


def test_random_3():
    assert values(rotate_list(linked(16, -12, 7, -1), 24)) == [16, -12, 7, -1]


def test_random_4():
    assert values(rotate_list(linked(18, 5), 11)) == [5, 18]


def test_random_5():
    assert values(rotate_list(linked(-6, 6, -3, -13), 16)) == [-6, 6, -3, -13]


def test_random_6():
    assert values(rotate_list(linked(14, 9, -19, -3, -10), 10)) == [14, 9, -19, -3, -10]


def test_random_7():
    assert values(rotate_list(linked(0, 18, -2, -12, -6, 14, 16), 24)) == [-6, 14, 16, 0, 18, -2, -12]


def test_random_8():
    assert values(rotate_list(linked(-2, -9, -1, 1, -10, 8, 8, 5), 18)) == [8, 5, -2, -9, -1, 1, -10, 8]


def test_random_9():
    assert values(rotate_list(linked(1, 9, 12, 7, -20, -2, -1), 9)) == [-2, -1, 1, 9, 12, 7, -20]


def test_random_10():
    assert values(rotate_list(linked(-13, -1, -19, 12), 19)) == [-1, -19, 12, -13]


def test_random_11():
    assert values(rotate_list(linked(-4, 13), 4)) == [-4, 13]


def test_random_12():
    assert values(rotate_list(linked(20, -4, 11, 13, -5), 18)) == [11, 13, -5, 20, -4]


def test_random_13():
    assert values(rotate_list(linked(11, 4, 16, -13, 8, 10, -3, -10), 14)) == [16, -13, 8, 10, -3, -10, 11, 4]


def test_random_14():
    assert values(rotate_list(linked(-7, 19, -3), 4)) == [-3, -7, 19]


def test_random_15():
    assert values(rotate_list(linked(12, 19, 3, 8, 7, 11), 23)) == [19, 3, 8, 7, 11, 12]


def test_random_16():
    assert values(rotate_list(linked(5, -19), 16)) == [5, -19]


def test_random_17():
    assert values(rotate_list(linked(-10, 10, 15, -15), 4)) == [-10, 10, 15, -15]


def test_random_18():
    assert values(rotate_list(linked(-13, -17, 11), 16)) == [11, -13, -17]


def test_random_19():
    assert values(rotate_list(linked(11, 8, -12, -4), 20)) == [11, 8, -12, -4]


def test_random_20():
    assert values(rotate_list(linked(-12, 8, -7, -10), 7)) == [8, -7, -10, -12]


def test_random_21():
    assert values(rotate_list(linked(-7, 17, -14, 16, 5), 15)) == [-7, 17, -14, 16, 5]


def test_random_22():
    assert values(rotate_list(linked(-12, 1, -18, 7, 11), 25)) == [-12, 1, -18, 7, 11]


def test_random_23():
    assert values(rotate_list(linked(0, -19, 7, 1, -10), 10)) == [0, -19, 7, 1, -10]


def test_random_24():
    assert values(rotate_list(linked(7, 3, 4), 2)) == [3, 4, 7]


def test_random_25():
    assert values(rotate_list(linked(3, -11, 15, 14, -12, 12, -5), 20)) == [-11, 15, 14, -12, 12, -5, 3]


def test_every_call_starts_fresh():
    tests = [test_example, test_more_than_the_length, test_not_at_all, test_full_circle, test_one_node,
             test_empty_or_not, test_all_but_one, test_several_full_circles,
             test_one_more_than_the_length, test_biggest_possible_number, test_equal_values,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
