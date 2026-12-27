# Tests for merge_k_sorted_lists.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from merge_k_sorted_lists import ListNode, merge_all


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


def merged(lists):
    # merged([[1, 4], [2]]) joins 1 -> 4 and 2, and returns the values.
    return values(merge_all([linked(*items) for items in lists]))


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert values(merge_all([linked(1, 4, 5), linked(1, 3, 4), linked(2, 6)])) == [1, 1, 2, 3, 4, 4, 5, 6]


def test_one_list():
    assert values(merge_all([linked(7, 8)])) == [7, 8]


def test_nothing_in_them():
    assert values(merge_all([None, linked(3)])) == [3]
    assert values(merge_all([None])) == []
    assert values(merge_all([])) == []


def test_some_are_empty():
    assert values(merge_all([None, linked(2), None, linked(1)])) == [1, 2]


def test_many_lists():
    assert values(merge_all([linked(i, i + 250) for i in range(250)])) == list(range(500))


def test_negative_numbers():
    assert values(merge_all([linked(-3, 0), linked(-5, 2)])) == [-5, -3, 0, 2]


def test_all_equal():
    assert plain(merged([[1, 1], [1], [1, 1]])) == [1, 1, 1, 1, 1]


def test_one_after_the_other():
    assert plain(merged([[1, 2], [3, 4], [5, 6]])) == [1, 2, 3, 4, 5, 6]


def test_last_list_is_smallest():
    assert plain(merged([[7, 8], [4, 5], [1]])) == [1, 4, 5, 7, 8]


def test_very_different_lengths():
    assert plain(merged([[5], [1, 2, 3, 4, 6, 7, 8], [0]])) == [0, 1, 2, 3, 4, 5, 6, 7, 8]


def test_first_is_empty():
    assert plain(merged([[], [1, 3], [2]])) == [1, 2, 3]


def test_last_is_empty():
    assert plain(merged([[2], [1, 3], []])) == [1, 2, 3]


def test_random_1():
    assert plain(merged([[0, 9, 13, 19, 21]])) == [0, 9, 13, 19, 21]


def test_random_2():
    assert plain(merged([[], [], [10], [24], [-12, -1, 22]])) == [-12, -1, 10, 22, 24]


def test_random_3():
    assert plain(merged([[4], [], [3, 11, 14, 21], [5, 17], []])) == [3, 4, 5, 11, 14, 17, 21]


def test_random_4():
    assert plain(merged([[], [-14, 13, 17], [16, 17]])) == [-14, 13, 16, 17, 17]


def test_random_5():
    assert plain(merged([[-10, 20, 21, 21], []])) == [-10, 20, 21, 21]


def test_random_6():
    assert plain(merged([[], [-11, 6, 18, 23], [-7, -1, 23, 26], [-8, 17, 21]])) == [-11, -8, -7, -1, 6, 17, 18, 21, 23, 23, 26]


def test_random_7():
    assert plain(merged([[-5, -2]])) == [-5, -2]


def test_random_8():
    assert plain(merged([[-8, 7, 14, 22, 28], [4], [4]])) == [-8, 4, 4, 7, 14, 22, 28]


def test_random_9():
    assert plain(merged([[21], [8, 13], [], [-11, -11, 4, 7], []])) == [-11, -11, 4, 7, 8, 13, 21]


def test_random_10():
    assert plain(merged([[-14, -11, -6], [-13], [], [0, 17, 20, 26, 30]])) == [-14, -13, -11, -6, 0, 17, 20, 26, 30]


def test_random_11():
    assert plain(merged([[-8, -6, -1], [-4, 6, 14, 22, 30], [-4, 0, 25]])) == [-8, -6, -4, -4, -1, 0, 6, 14, 22, 25, 30]


def test_random_12():
    assert plain(merged([[], [5, 7, 10, 21], [-10, -8, 5, 14], [-13, -9, 5, 8, 25], [20, 20]])) == [-13, -10, -9, -8, 5, 5, 5, 7, 8, 10, 14, 20, 20, 21, 25]


def test_random_13():
    assert plain(merged([[-7, -3, 12], [-4, -1, 3, 19], [], [0, 15, 20], [-10, -9, 14, 14]])) == [-10, -9, -7, -4, -3, -1, 0, 3, 12, 14, 14, 15, 19, 20]


def test_random_14():
    assert plain(merged([[4, 22, 30]])) == [4, 22, 30]


def test_random_15():
    assert plain(merged([[2, 5, 27, 29, 29], [-7, -6, 2, 11, 29], [], [0], [-11, 6, 20]])) == [-11, -7, -6, 0, 2, 2, 5, 6, 11, 20, 27, 29, 29, 29]


def test_random_16():
    assert plain(merged([[-3, -2, 4, 5, 8]])) == [-3, -2, 4, 5, 8]


def test_random_17():
    assert plain(merged([[], [-2, 13, 26]])) == [-2, 13, 26]


def test_random_18():
    assert plain(merged([[-5, -1], [-8]])) == [-8, -5, -1]


def test_random_19():
    assert plain(merged([[-6, 0, 18, 25, 26], [-14, 0, 17, 18, 25], [0, 30], [-13, 4, 13, 14, 16], [-15, 9]])) == [-15, -14, -13, -6, 0, 0, 0, 4, 9, 13, 14, 16, 17, 18, 18, 25, 25, 26, 30]


def test_random_20():
    assert plain(merged([[-13, -9, 1, 6, 25], [], [], [0, 11, 22]])) == [-13, -9, 0, 1, 6, 11, 22, 25]


def test_random_21():
    assert plain(merged([[-8], [14, 15], [8], [-10, 3, 9, 17, 30]])) == [-10, -8, 3, 8, 9, 14, 15, 17, 30]


def test_random_22():
    assert plain(merged([[-13, -11, -1, 0, 9], [], [-12, -3, -1, 7, 27]])) == [-13, -12, -11, -3, -1, -1, 0, 7, 9, 27]


def test_random_23():
    assert plain(merged([[], [-9, 2, 27], [-15, 20]])) == [-15, -9, 2, 20, 27]


def test_random_24():
    assert plain(merged([[-11], [14, 23], [8, 21]])) == [-11, 8, 14, 21, 23]


def test_random_25():
    assert plain(merged([[], [], [-11, 7, 29], [-14, -3, 5, 18, 29]])) == [-14, -11, -3, 5, 7, 18, 29, 29]


def test_every_call_starts_fresh():
    tests = [test_all_equal, test_one_after_the_other, test_last_list_is_smallest,
             test_very_different_lengths, test_first_is_empty, test_last_is_empty, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
