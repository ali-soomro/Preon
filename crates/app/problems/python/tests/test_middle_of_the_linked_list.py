# Tests for middle_of_the_linked_list.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from middle_of_the_linked_list import ListNode, middle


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
    assert values(middle(linked(1, 2, 3, 4, 5))) == [3, 4, 5]


def test_even_length():
    assert values(middle(linked(1, 2, 3, 4, 5, 6))) == [4, 5, 6]


def test_one_node():
    assert values(middle(linked(1))) == [1]


def test_two_nodes():
    assert values(middle(linked(1, 2))) == [2]


def test_the_node_itself():
    head = linked(1, 2, 3)
    assert middle(head) is head.next


def test_three_nodes():
    assert values(middle(linked(1, 2, 3))) == [2, 3]


def test_four_nodes():
    assert values(middle(linked(1, 2, 3, 4))) == [3, 4]


def test_equal_values():
    assert values(middle(linked(5, 5, 5, 5, 5))) == [5, 5, 5]


def test_many_nodes():
    assert values(middle(linked(*range(1_001)))) == list(range(500, 1_001))


def test_many_nodes_even():
    assert values(middle(linked(*range(1_000)))) == list(range(500, 1_000))


def test_random_1():
    assert values(middle(linked(17, -16, -3, 1, 2, -15, 18, 11))) == [2, -15, 18, 11]


def test_random_2():
    assert values(middle(linked(4, 7, -18, -2, -16))) == [-18, -2, -16]


def test_random_3():
    assert values(middle(linked(-16, -2, -2, 17, 0, -4))) == [17, 0, -4]


def test_random_4():
    assert values(middle(linked(-12, -15, 15, 7, 20, 0, 18, -1, 10, -15, -16, 17))) == [18, -1, 10, -15, -16, 17]


def test_random_5():
    assert values(middle(linked(-15, 17, 11, -12, 20, 7, 16, 14, 0, 0))) == [7, 16, 14, 0, 0]


def test_random_6():
    assert values(middle(linked(0, -17, 10, 3, 13))) == [10, 3, 13]


def test_random_7():
    assert values(middle(linked(12, 11, 1, -6, 18, -10, 6, -9, 15, 13))) == [-10, 6, -9, 15, 13]


def test_random_8():
    assert values(middle(linked(8, 6))) == [6]


def test_random_9():
    assert values(middle(linked(19, -12, -18, 20, -20, -6, -13, -7, -7))) == [-20, -6, -13, -7, -7]


def test_random_10():
    assert values(middle(linked(-13, -10, -15, -1, 2, -10))) == [-1, 2, -10]


def test_random_11():
    assert values(middle(linked(-15, -4, -15, -7, 3, -18, -18))) == [-7, 3, -18, -18]


def test_random_12():
    assert values(middle(linked(10, 18, 9, -8, -6, 11, 10))) == [-8, -6, 11, 10]


def test_random_13():
    assert values(middle(linked(6, -19, 4, -5, 7, -4, -11, 20))) == [7, -4, -11, 20]


def test_random_14():
    assert values(middle(linked(-10, 17, 12, 4, 20, 0, 7, 8, -12, 8, -12))) == [0, 7, 8, -12, 8, -12]


def test_random_15():
    assert values(middle(linked(16, -20, -7, -19, -16, -13, -2))) == [-19, -16, -13, -2]


def test_random_16():
    assert values(middle(linked(19, 10, -2, 14, 9, 19))) == [14, 9, 19]


def test_random_17():
    assert values(middle(linked(-15, 2, -6, -3, 12, 13, 15))) == [-3, 12, 13, 15]


def test_random_18():
    assert values(middle(linked(-3, -9, -9, -18))) == [-9, -18]


def test_random_19():
    assert values(middle(linked(-4, -10, 7, 2, 2))) == [7, 2, 2]


def test_random_20():
    assert values(middle(linked(-15, -8, -15, 12, -12, -7, -17, -2, 8, 19, -17))) == [-7, -17, -2, 8, 19, -17]


def test_random_21():
    assert values(middle(linked(0, 18, 5, -6, 6, 9, 3, -19, -2, 7, -2, 16))) == [3, -19, -2, 7, -2, 16]


def test_random_22():
    assert values(middle(linked(-12, -3, -9, 16, 16, 18, -20, 5, -16, -20, 7))) == [18, -20, 5, -16, -20, 7]


def test_random_23():
    assert values(middle(linked(5, -19, 18))) == [-19, 18]


def test_random_24():
    assert values(middle(linked(-19, 4, 19, 8, -8, 17, -12, -3, -18, 7, 18, -14))) == [-12, -3, -18, 7, 18, -14]


def test_random_25():
    assert values(middle(linked(-5, 14, 4, 4, -7, -3, 4, -11))) == [-7, -3, 4, -11]


def test_every_call_starts_fresh():
    tests = [test_example, test_even_length, test_one_node, test_two_nodes, test_the_node_itself,
             test_three_nodes, test_four_nodes, test_equal_values, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
