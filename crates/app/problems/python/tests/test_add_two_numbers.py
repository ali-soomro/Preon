# Tests for add_two_numbers.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from add_two_numbers import ListNode, add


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
    assert values(add(linked(2, 4, 3), linked(5, 6, 4))) == [7, 0, 8]


def test_zeros():
    assert values(add(linked(0), linked(0))) == [0]


def test_one_more_digit():
    assert values(add(linked(5), linked(5))) == [0, 1]


def test_carrying_on():
    assert values(add(linked(9, 9, 9, 9, 9, 9, 9), linked(9, 9, 9, 9))) == [8, 9, 9, 9, 0, 0, 0, 1]


def test_different_lengths():
    assert values(add(linked(1, 8), linked(0))) == [1, 8]


def test_second_is_longer():
    assert values(add(linked(1), linked(9, 9))) == [0, 0, 1]


def test_nothing_to_carry():
    assert values(add(linked(1), linked(2, 3))) == [3, 3]


def test_carry_runs_through_the_longer_one():
    assert values(add(linked(1), linked(9, 9, 9))) == [0, 0, 0, 1]


def test_zeros_inside():
    assert values(add(linked(0, 0, 1), linked(0, 0, 9))) == [0, 0, 0, 1]


def test_nine_from_a_carry():
    assert values(add(linked(5, 8), linked(5))) == [0, 9]


def test_carry_stops_halfway():
    assert values(add(linked(9, 9, 1), linked(1))) == [0, 0, 2]


def test_too_long_for_any_int():
    assert values(add(linked(*[9] * 30), linked(1))) == [0] * 30 + [1]


def test_random_1():
    assert values(add(linked(2, 8, 9, 6, 2), linked(6, 7, 9, 5))) == [8, 5, 9, 2, 3]


def test_random_2():
    assert values(add(linked(9, 4, 0, 4, 5), linked(5, 2, 9, 5))) == [4, 7, 9, 9, 5]


def test_random_3():
    assert values(add(linked(9, 6, 1, 9, 5, 4), linked(2, 5, 3, 5, 9))) == [1, 2, 5, 4, 5, 5]


def test_random_4():
    assert values(add(linked(5, 4), linked(7, 1))) == [2, 6]


def test_random_5():
    assert values(add(linked(4, 9, 9, 6), linked(7))) == [1, 0, 0, 7]


def test_random_6():
    assert values(add(linked(2, 5, 5, 4), linked(2))) == [4, 5, 5, 4]


def test_random_7():
    assert values(add(linked(3, 1, 6), linked(0, 1, 9, 1, 4))) == [3, 2, 5, 2, 4]


def test_random_8():
    assert values(add(linked(4), linked(9, 7))) == [3, 8]


def test_random_9():
    assert values(add(linked(1, 1, 3, 1, 5), linked(7, 0, 7))) == [8, 1, 0, 2, 5]


def test_random_10():
    assert values(add(linked(0), linked(9, 3, 2))) == [9, 3, 2]


def test_random_11():
    assert values(add(linked(2, 3), linked(5, 3, 8))) == [7, 6, 8]


def test_random_12():
    assert values(add(linked(6), linked(5, 4, 3, 2))) == [1, 5, 3, 2]


def test_random_13():
    assert values(add(linked(1, 7, 3), linked(9, 8, 0, 6, 8, 6))) == [0, 6, 4, 6, 8, 6]


def test_random_14():
    assert values(add(linked(0, 9, 7, 2, 4), linked(5, 5, 9, 8, 0, 6))) == [5, 4, 7, 1, 5, 6]


def test_random_15():
    assert values(add(linked(3, 8, 8, 3, 4), linked(8, 5, 8, 3, 8))) == [1, 4, 7, 7, 2, 1]


def test_random_16():
    assert values(add(linked(5, 7), linked(3, 9, 1, 9))) == [8, 6, 2, 9]


def test_random_17():
    assert values(add(linked(8), linked(0, 2))) == [8, 2]


def test_random_18():
    assert values(add(linked(4, 6, 1, 5, 7), linked(5))) == [9, 6, 1, 5, 7]


def test_random_19():
    assert values(add(linked(4), linked(5, 7, 0, 3, 6, 6))) == [9, 7, 0, 3, 6, 6]


def test_random_20():
    assert values(add(linked(5, 9, 1, 4, 2, 9), linked(6, 7, 9, 4))) == [1, 7, 1, 9, 2, 9]


def test_random_21():
    assert values(add(linked(8), linked(6))) == [4, 1]


def test_random_22():
    assert values(add(linked(5, 6, 1, 0, 4, 5), linked(3, 1))) == [8, 7, 1, 0, 4, 5]


def test_random_23():
    assert values(add(linked(2, 8, 0, 2, 6, 6), linked(0, 3, 9, 1, 4))) == [2, 1, 0, 4, 0, 7]


def test_random_24():
    assert values(add(linked(0, 0, 2, 3, 6, 9), linked(1, 9))) == [1, 9, 2, 3, 6, 9]


def test_random_25():
    assert values(add(linked(4, 3, 5), linked(1, 4, 4))) == [5, 7, 9]


def test_every_call_starts_fresh():
    tests = [test_example, test_zeros, test_one_more_digit, test_carrying_on, test_different_lengths,
             test_second_is_longer, test_nothing_to_carry, test_carry_runs_through_the_longer_one,
             test_zeros_inside, test_nine_from_a_carry, test_carry_stops_halfway,
             test_too_long_for_any_int, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
