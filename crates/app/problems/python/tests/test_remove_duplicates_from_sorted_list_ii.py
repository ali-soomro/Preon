# Tests for remove_duplicates_from_sorted_list_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from remove_duplicates_from_sorted_list_ii import ListNode, drop_repeated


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
    assert values(drop_repeated(linked(1, 2, 3, 3, 4, 4, 5))) == [1, 2, 5]


def test_at_the_start():
    assert values(drop_repeated(linked(1, 1, 1, 2, 3))) == [2, 3]


def test_at_the_end():
    assert values(drop_repeated(linked(1, 2, 2))) == [1]


def test_nothing_repeated():
    assert values(drop_repeated(linked(1, 2, 3))) == [1, 2, 3]


def test_negative_numbers():
    assert values(drop_repeated(linked(-3, -3, -1, 0, 0, 4))) == [-1, 4]


def test_everything_or_nothing():
    assert values(drop_repeated(linked(7))) == [7]
    assert drop_repeated(linked(7, 7, 8, 8)) is None


def test_starts_with_zero():
    assert values(drop_repeated(linked(0, 1, 2))) == [0, 1, 2]


def test_two_groups_side_by_side():
    assert values(drop_repeated(linked(1, 2, 2, 3, 3, 4))) == [1, 4]


def test_three_groups_and_then_one():
    assert values(drop_repeated(linked(1, 1, 2, 2, 3, 3, 4))) == [4]


def test_only_the_first_is_left():
    assert values(drop_repeated(linked(1, 2, 2, 3, 3))) == [1]


def test_three_of_a_kind():
    assert values(drop_repeated(linked(1, 2, 2, 2, 3))) == [1, 3]


def test_zeros_at_the_start():
    assert values(drop_repeated(linked(0, 0, 1))) == [1]


def test_random_1():
    assert values(drop_repeated(linked(-3, -3, -3, -2, -2, 1, 2, 3, 4))) == [1, 2, 3, 4]


def test_random_2():
    assert values(drop_repeated(linked(-3, -3, -3, -2, 3, 5))) == [-2, 3, 5]


def test_random_3():
    assert values(drop_repeated(linked(1, 1, 4))) == [4]


def test_random_4():
    assert values(drop_repeated(linked(-2, -1, 0, 2, 4))) == [-2, -1, 0, 2, 4]


def test_random_5():
    assert values(drop_repeated(linked(-3, -1, 0, 1, 1, 2, 2, 3, 5, 5))) == [-3, -1, 0, 3]


def test_random_6():
    assert values(drop_repeated(linked(-2, -2, -2, -2, -1, 3, 4))) == [-1, 3, 4]


def test_random_7():
    assert values(drop_repeated(linked(-3, -2, 1))) == [-3, -2, 1]


def test_random_8():
    assert values(drop_repeated(linked(-3, -3, -3, -2, -2, 0, 2, 2, 3, 4))) == [0, 3, 4]


def test_random_9():
    assert values(drop_repeated(linked(1, 2, 2, 5))) == [1, 5]


def test_random_10():
    assert values(drop_repeated(linked(-2, -2, -1, -1, 1, 2, 3, 4))) == [1, 2, 3, 4]


def test_random_11():
    assert values(drop_repeated(linked(-1, -1, 0, 0, 1, 4, 4, 4, 5))) == [1, 5]


def test_random_12():
    assert values(drop_repeated(linked(0, 1, 3, 3, 5))) == [0, 1, 5]


def test_random_13():
    assert values(drop_repeated(linked(-3, -3, -2, 0, 1, 3))) == [-2, 0, 1, 3]


def test_random_14():
    assert values(drop_repeated(linked(-2, -1, 0, 2, 5, 5))) == [-2, -1, 0, 2]


def test_random_15():
    assert values(drop_repeated(linked(-3, -3, -3, -1, 0, 2, 2, 4, 5))) == [-1, 0, 4, 5]


def test_random_16():
    assert values(drop_repeated(linked(-1, 1, 1, 1, 2, 2, 3, 3, 4))) == [-1, 4]


def test_random_17():
    assert values(drop_repeated(linked(-3, -2, -1, -1, 1, 3))) == [-3, -2, 1, 3]


def test_random_18():
    assert values(drop_repeated(linked(-2, 0, 1, 1, 2, 3, 3, 3, 4))) == [-2, 0, 2, 4]


def test_random_19():
    assert values(drop_repeated(linked(-2, 0, 1, 1, 2, 4, 4, 5, 5))) == [-2, 0, 2]


def test_random_20():
    assert values(drop_repeated(linked(-2, -1, 0, 0, 1, 1, 2, 5, 5))) == [-2, -1, 2]


def test_random_21():
    assert values(drop_repeated(linked(-1, 0, 4))) == [-1, 0, 4]


def test_random_22():
    assert values(drop_repeated(linked(-3, -1, -1, 2, 2, 3, 3, 4, 5))) == [-3, 4, 5]


def test_random_23():
    assert values(drop_repeated(linked(-2, -2, 5))) == [5]


def test_random_24():
    assert values(drop_repeated(linked(-3, -1, 1))) == [-3, -1, 1]


def test_random_25():
    assert values(drop_repeated(linked(-3, 0, 2, 2, 3, 3, 4, 5))) == [-3, 0, 4, 5]


def test_every_call_starts_fresh():
    tests = [test_example, test_at_the_start, test_at_the_end, test_nothing_repeated,
             test_negative_numbers, test_everything_or_nothing, test_starts_with_zero,
             test_two_groups_side_by_side, test_three_groups_and_then_one, test_only_the_first_is_left,
             test_three_of_a_kind, test_zeros_at_the_start, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
