# Tests for reverse_linked_list.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from reverse_linked_list import ListNode, reverse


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
    assert values(reverse(linked(1, 2, 3, 4, 5))) == [5, 4, 3, 2, 1]


def test_two_nodes():
    assert values(reverse(linked(1, 2))) == [2, 1]


def test_one_node():
    assert values(reverse(linked(7))) == [7]


def test_longer():
    assert values(reverse(linked(*range(500)))) == list(range(499, -1, -1))


def test_empty_or_not():
    assert values(reverse(linked(1, 2))) == [2, 1]
    assert reverse(None) is None


def test_equal_values():
    assert values(reverse(linked(1, 1, 2))) == [2, 1, 1]


def test_same_in_both_directions():
    assert values(reverse(linked(1, 2, 1))) == [1, 2, 1]


def test_three_nodes():
    assert values(reverse(linked(0, 1, 2))) == [2, 1, 0]


def test_random_1():
    assert values(reverse(linked(-4, 5, -13, -2))) == [-2, -13, 5, -4]


def test_random_2():
    assert values(reverse(linked(12, -3, -11, -5))) == [-5, -11, -3, 12]


def test_random_3():
    assert values(reverse(linked(15, 11, 7, -20, -1, -16, 11, 5))) == [5, 11, -16, -1, -20, 7, 11, 15]


def test_random_4():
    assert values(reverse(linked(5, 17, 19, 8, 13, -2))) == [-2, 13, 8, 19, 17, 5]


def test_random_5():
    assert values(reverse(linked(3, -10, -10, 17, -20, 1))) == [1, -20, 17, -10, -10, 3]


def test_random_6():
    assert values(reverse(linked(1, -20, 12, 13, -6))) == [-6, 13, 12, -20, 1]


def test_random_7():
    assert values(reverse(linked(-10, -16, -8, -7, -19, -9, -5, -2))) == [-2, -5, -9, -19, -7, -8, -16, -10]


def test_random_8():
    assert values(reverse(linked(-3, 7, -14, -3, 17))) == [17, -3, -14, 7, -3]


def test_random_9():
    assert values(reverse(linked(20, 10))) == [10, 20]


def test_random_10():
    assert values(reverse(linked(6, 7, 17, -16, 14, 9, 15))) == [15, 9, 14, -16, 17, 7, 6]


def test_random_11():
    assert values(reverse(linked(-15, 14, 1, 5))) == [5, 1, 14, -15]


def test_random_12():
    assert values(reverse(linked(10, -5, 16, 15, 7, 3))) == [3, 7, 15, 16, -5, 10]


def test_random_13():
    assert values(reverse(linked(16, 9, 5, -1, 18))) == [18, -1, 5, 9, 16]


def test_random_14():
    assert values(reverse(linked(-14, 18, 15))) == [15, 18, -14]


def test_random_15():
    assert values(reverse(linked(-7, 11, 20, 4, 5, -7))) == [-7, 5, 4, 20, 11, -7]


def test_random_16():
    assert values(reverse(linked(-4, -4, 5, 5, -2, 6, -17))) == [-17, 6, -2, 5, 5, -4, -4]


def test_random_17():
    assert values(reverse(linked(12, -15, 12, 11, 17, -1, 18))) == [18, -1, 17, 11, 12, -15, 12]


def test_random_18():
    assert values(reverse(linked(-1, 9, 4, 15, 0))) == [0, 15, 4, 9, -1]


def test_random_19():
    assert values(reverse(linked(-17, -3, 15))) == [15, -3, -17]


def test_random_20():
    assert values(reverse(linked(-6, 14, -19, -10))) == [-10, -19, 14, -6]


def test_random_21():
    assert values(reverse(linked(6, -19, -11, -20, 10))) == [10, -20, -11, -19, 6]


def test_random_22():
    assert values(reverse(linked(-17, 11, 18, -4, 0))) == [0, -4, 18, 11, -17]


def test_random_23():
    assert values(reverse(linked(-12, -13, -3, -2, -18, -5, -8, 5, 11))) == [11, 5, -8, -5, -18, -2, -3, -13, -12]


def test_random_24():
    assert values(reverse(linked(6, 18, 8, -12, 10, 18, -10, -20))) == [-20, -10, 18, 10, -12, 8, 18, 6]


def test_random_25():
    assert values(reverse(linked(-18, 0, -4, 12))) == [12, -4, 0, -18]


def test_every_call_starts_fresh():
    tests = [test_example, test_two_nodes, test_one_node, test_empty_or_not, test_equal_values,
             test_same_in_both_directions, test_three_nodes, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
