# Tests for merge_two_sorted_lists.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from merge_two_sorted_lists import ListNode, merge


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
    assert values(merge(linked(1, 2, 4), linked(1, 3, 4))) == [1, 1, 2, 3, 4, 4]


def test_one_is_empty():
    assert values(merge(None, linked(0))) == [0]


def test_all_smaller():
    assert values(merge(linked(5, 6), linked(1, 2))) == [1, 2, 5, 6]


def test_negative_numbers():
    assert values(merge(linked(-9, 3), linked(-5, 7, 8))) == [-9, -5, 3, 7, 8]


def test_different_lengths():
    assert values(merge(linked(2), linked(1, 3, 5, 7))) == [1, 2, 3, 5, 7]


def test_second_is_empty():
    assert values(merge(linked(0), None)) == [0]


def test_both_empty_or_not():
    assert values(merge(linked(1), linked(2))) == [1, 2]
    assert merge(None, None) is None


def test_all_equal():
    assert values(merge(linked(2, 2), linked(2, 2, 2))) == [2, 2, 2, 2, 2]


def test_taking_turns():
    assert values(merge(linked(1, 3, 5), linked(2, 4, 6))) == [1, 2, 3, 4, 5, 6]


def test_all_bigger():
    assert values(merge(linked(1, 2), linked(5, 6))) == [1, 2, 5, 6]


def test_longer():
    assert values(merge(linked(*range(0, 400, 2)), linked(*range(1, 400, 2)))) == list(range(400))


def test_random_1():
    assert values(merge(None, linked(-15, 10))) == [-15, 10]


def test_random_2():
    assert values(merge(linked(-17, -9, -5, 4), linked(-9, 4, 15))) == [-17, -9, -9, -5, 4, 4, 15]


def test_random_3():
    assert values(merge(None, linked(-19, -10, 2, 17))) == [-19, -10, 2, 17]


def test_random_4():
    assert values(merge(linked(-8, -2, 7, 15, 17, 18), None)) == [-8, -2, 7, 15, 17, 18]


def test_random_5():
    assert values(merge(linked(-12, -3), linked(-15, -10, 0, 4, 12, 16))) == [-15, -12, -10, -3, 0, 4, 12, 16]


def test_random_6():
    assert values(merge(linked(-8), None)) == [-8]


def test_random_7():
    assert values(merge(None, linked(-19, 11, 20))) == [-19, 11, 20]


def test_random_8():
    assert values(merge(linked(-15), None)) == [-15]


def test_random_9():
    assert values(merge(linked(-18), linked(-11, -5, -3))) == [-18, -11, -5, -3]


def test_random_10():
    assert values(merge(linked(-13, 8, 10), linked(-17, -5, -4, -2))) == [-17, -13, -5, -4, -2, 8, 10]


def test_random_11():
    assert values(merge(linked(-6, -2, 5), linked(0))) == [-6, -2, 0, 5]


def test_random_12():
    assert values(merge(linked(-19, 4), linked(-7, 12))) == [-19, -7, 4, 12]


def test_random_13():
    assert values(merge(linked(-15, -3, -2, 0, 8), linked(-10))) == [-15, -10, -3, -2, 0, 8]


def test_random_14():
    assert values(merge(linked(-10, 0, 15, 16, 20), linked(-17, -15, -10, 14, 15))) == [-17, -15, -10, -10, 0, 14, 15, 15, 16, 20]


def test_random_15():
    assert values(merge(linked(11), None)) == [11]


def test_random_16():
    assert values(merge(linked(1, 4, 10, 11, 12, 20), None)) == [1, 4, 10, 11, 12, 20]


def test_random_17():
    assert values(merge(linked(-13, 5, 9, 12, 15, 18), linked(-12, 9, 9))) == [-13, -12, 5, 9, 9, 9, 12, 15, 18]


def test_random_18():
    assert values(merge(linked(-9, 8, 12), linked(-19, -8, 18))) == [-19, -9, -8, 8, 12, 18]


def test_random_19():
    assert values(merge(linked(-19, -19, -12, 11), linked(-20, -18, -3, 4))) == [-20, -19, -19, -18, -12, -3, 4, 11]


def test_random_20():
    assert values(merge(linked(1), linked(-19, -15, -12, -1))) == [-19, -15, -12, -1, 1]


def test_random_21():
    assert values(merge(linked(-2), linked(-17))) == [-17, -2]


def test_random_22():
    assert values(merge(None, linked(-17, -4, 7, 7, 14, 14))) == [-17, -4, 7, 7, 14, 14]


def test_random_23():
    assert values(merge(linked(-13, -3, 4, 19), linked(-20, -16, 7, 10))) == [-20, -16, -13, -3, 4, 7, 10, 19]


def test_random_24():
    assert values(merge(linked(8, 10, 12), linked(-8, -4, 1, 10))) == [-8, -4, 1, 8, 10, 10, 12]


def test_random_25():
    assert values(merge(None, linked(-4, 2))) == [-4, 2]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_is_empty, test_all_smaller, test_negative_numbers,
             test_different_lengths, test_second_is_empty, test_both_empty_or_not, test_all_equal,
             test_taking_turns, test_all_bigger, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
