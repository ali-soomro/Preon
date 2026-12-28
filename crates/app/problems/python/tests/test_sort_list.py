# Tests for sort_list.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from sort_list import ListNode, sort_list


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
    assert values(sort_list(linked(4, 2, 1, 3))) == [1, 2, 3, 4]


def test_negative_numbers():
    assert values(sort_list(linked(-1, 5, 3, 4, 0))) == [-1, 0, 3, 4, 5]


def test_equal_numbers():
    assert values(sort_list(linked(2, 1, 2, 1))) == [1, 1, 2, 2]


def test_one_node():
    assert values(sort_list(linked(1))) == [1]


def test_already_in_order():
    assert values(sort_list(linked(1, 2, 3))) == [1, 2, 3]


def test_long_list():
    for step in (7_919, 7_927, 7_933):
        numbers = [i * step % 39_989 for i in range(39_989)]
        assert values(sort_list(linked(*numbers))) == list(range(39_989))


def test_two_nodes():
    assert values(sort_list(linked(2, 1))) == [1, 2]


def test_falling():
    assert values(sort_list(linked(5, 4, 3, 2, 1))) == [1, 2, 3, 4, 5]


def test_smallest_comes_last():
    assert values(sort_list(linked(2, 3, 4, 1))) == [1, 2, 3, 4]


def test_all_equal():
    assert values(sort_list(linked(7, 7, 7))) == [7, 7, 7]


def test_biggest_and_smallest_numbers():
    assert values(sort_list(linked(2_147_483_647, 0, -2_147_483_648))) == [-2_147_483_648, 0, 2_147_483_647]


def test_random_1():
    assert values(sort_list(linked(15, -6, -1, 6, -16))) == [-16, -6, -1, 6, 15]


def test_random_2():
    assert values(sort_list(linked(-15, -11, -20))) == [-20, -15, -11]


def test_random_3():
    assert values(sort_list(linked(-9, 10, -10, 8, 0, -8))) == [-10, -9, -8, 0, 8, 10]


def test_random_4():
    assert values(sort_list(linked(-3, 17, 3, 20))) == [-3, 3, 17, 20]


def test_random_5():
    assert values(sort_list(linked(-10, 19, -14, -12, -19, -17, 11))) == [-19, -17, -14, -12, -10, 11, 19]


def test_random_6():
    assert values(sort_list(linked(-13, -3, 18, 5, -14, -19, -18, 5))) == [-19, -18, -14, -13, -3, 5, 5, 18]


def test_random_7():
    assert values(sort_list(linked(5, 5, -19, 18, -10, 17, -3, -3))) == [-19, -10, -3, -3, 5, 5, 17, 18]


def test_random_8():
    assert values(sort_list(linked(13, 8, 5, 12, -20, 5))) == [-20, 5, 5, 8, 12, 13]


def test_random_9():
    assert values(sort_list(linked(15, 11, 15, -3, 0, 2, 19, 18, 0))) == [-3, 0, 0, 2, 11, 15, 15, 18, 19]


def test_random_10():
    assert values(sort_list(linked(-3, 12, -9, 14, -5, 5, -5))) == [-9, -5, -5, -3, 5, 12, 14]


def test_random_11():
    assert values(sort_list(linked(20, -7, -19, -18, 18, 1, 1, 2, -16, 19))) == [-19, -18, -16, -7, 1, 1, 2, 18, 19, 20]


def test_random_12():
    assert values(sort_list(linked(9, 3))) == [3, 9]


def test_random_13():
    assert values(sort_list(linked(15, -17, -14, 4, 14, -8, 5, -19, 17))) == [-19, -17, -14, -8, 4, 5, 14, 15, 17]


def test_random_14():
    assert values(sort_list(linked(-20, 15, -14, -8, -18, -11))) == [-20, -18, -14, -11, -8, 15]


def test_random_15():
    assert values(sort_list(linked(-3, -2))) == [-3, -2]


def test_random_16():
    assert values(sort_list(linked(17, -18))) == [-18, 17]


def test_random_17():
    assert values(sort_list(linked(20, -5))) == [-5, 20]


def test_random_18():
    assert values(sort_list(linked(-17, 10, 15, 14))) == [-17, 10, 14, 15]


def test_random_19():
    assert values(sort_list(linked(12, 9))) == [9, 12]


def test_random_20():
    assert values(sort_list(linked(1, 0, 19))) == [0, 1, 19]


def test_random_21():
    assert values(sort_list(linked(16, -19, 12, 18, -13, -16, 2, 13, -1, 9))) == [-19, -16, -13, -1, 2, 9, 12, 13, 16, 18]


def test_random_22():
    assert values(sort_list(linked(20, -3, 0, 8, -19, -2, 12, 6))) == [-19, -3, -2, 0, 6, 8, 12, 20]


def test_random_23():
    assert values(sort_list(linked(-17, -18, 7, 6, -10, 8, 18, -11, -12, 20, -11))) == [-18, -17, -12, -11, -11, -10, 6, 7, 8, 18, 20]


def test_random_24():
    assert values(sort_list(linked(-13, 17, 16, 12, -19, -9, -2, 15, 11, 4))) == [-19, -13, -9, -2, 4, 11, 12, 15, 16, 17]


def test_random_25():
    assert values(sort_list(linked(-9, 12, 4, -11, -11, -2, 9, 1, 14, 9))) == [-11, -11, -9, -2, 1, 4, 9, 9, 12, 14]


def test_every_call_starts_fresh():
    tests = [test_example, test_negative_numbers, test_equal_numbers, test_one_node,
             test_already_in_order, test_two_nodes, test_falling, test_smallest_comes_last,
             test_all_equal, test_biggest_and_smallest_numbers, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
