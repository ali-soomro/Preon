# Tests for copy_list_with_random_pointer.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from copy_list_with_random_pointer import Node, copy_list


def check_copy(values, links):
    # links has the position that each node's random leads to.
    nodes = [Node(value) for value in values]
    for node, after, link in zip(nodes, nodes[1:] + [None], links):
        node.next = after
        node.random = None if link is None else nodes[link]
    copy, copies = copy_list(nodes[0]), []
    while copy:
        assert copy not in nodes, "part of the answer is an original node, not a copy"
        copies.append(copy)
        assert len(copies) <= len(nodes), "the copy is too long"
        copy = copy.next
    assert [node.val for node in copies] == values
    for i, (node, link) in enumerate(zip(copies, links)):
        expected = None if link is None else copies[link]
        assert node.random is expected, f"random is wrong in the copy at position {i}"
    for node, value, after, link in zip(nodes, values, nodes[1:] + [None], links):
        assert node.val == value and node.next is after and node.random is (None if link is None else nodes[link]), "the original was changed"
    again = copy_list(nodes[0])
    for _ in nodes:
        assert again not in copies and again.random not in copies, "a second copy of the same list has nodes of the first one"
        again = again.next


def test_example():
    check_copy([7, 13, 11, 10, 1], [None, 0, 4, 2, 0])


def test_to_itself():
    check_copy([1], [0])


def test_both_to_the_same():
    check_copy([1, 2], [1, 1])


def test_equal_values():
    check_copy([3, 3, 3], [None, 0, None])


def test_no_links():
    check_copy([1, 2, 3], [None, None, None])


def test_forwards():
    check_copy([1, 2, 3, 4], [3, 2, 1, None])


def test_to_the_second_of_equals():
    check_copy([3, 3], [1, None])


def test_one_node_without_a_link():
    check_copy([4], [None])


def test_everyone_to_the_first():
    check_copy([1, 2, 3, 4], [0, 0, 0, 0])


def test_everyone_to_the_last():
    check_copy([1, 2, 3, 4], [3, 3, 3, 3])


def test_everyone_to_itself():
    check_copy([1, 2, 3], [0, 1, 2])


def test_equal_values_crosswise():
    check_copy([5, 5, 5, 5], [2, 3, 0, 1])


def test_random_1():
    check_copy([9, 1, 3, 6, 3, 5], [None, 1, 0, 1, 0, 4])


def test_random_2():
    check_copy([9, 2, 3, 6, 2, 2], [0, 1, None, 2, 0, 2])


def test_random_3():
    check_copy([9, 4, 2, 7, 2, 5, 7], [3, 2, 1, 2, 4, 2, 2])


def test_random_4():
    check_copy([6, 8, 3, 8, 8], [None, 0, 4, 4, 0])


def test_random_5():
    check_copy([9, 7, 1, 8, 9], [3, 1, 3, 0, 4])


def test_random_6():
    check_copy([5, 4, 5, 4], [None, None, 0, 3])


def test_random_7():
    check_copy([7, 1, 9, 2, 1, 6, 2], [2, 1, 3, 0, 6, 3, None])


def test_random_8():
    check_copy([6, 2, 9], [0, 2, 2])


def test_random_9():
    check_copy([3, 2, 4, 5, 5, 9, 2], [5, 0, 3, 4, None, 4, 2])


def test_random_10():
    check_copy([2, 3, 5, 3, 1, 3], [1, None, 0, 5, 3, 2])


def test_random_11():
    check_copy([6, 5, 9, 7, 9], [3, 1, 4, 1, 4])


def test_random_12():
    check_copy([5, 7, 9, 1], [None, 0, 2, 1])


def test_random_13():
    check_copy([1, 8, 2, 2], [2, 0, None, 2])


def test_random_14():
    check_copy([8], [0])


def test_random_15():
    check_copy([2, 3, 1, 8, 4, 8], [1, 3, 1, 5, 3, 3])


def test_random_16():
    check_copy([8, 5, 3, 7, 3, 9], [2, 3, None, 4, None, 0])


def test_random_17():
    check_copy([9, 7, 8, 5, 4, 4, 9], [2, 3, 6, 2, 5, 5, 4])


def test_random_18():
    check_copy([1, 6], [1, None])


def test_random_19():
    check_copy([6, 6, 2], [1, 1, 0])


def test_random_20():
    check_copy([2, 4, 1, 7, 5], [None, None, 0, 1, 2])


def test_random_21():
    check_copy([4, 9, 6], [0, 1, 2])


def test_random_22():
    check_copy([2, 3, 1, 8, 5, 5, 3], [2, 0, 1, 2, 3, None, 6])


def test_random_23():
    check_copy([7, 4, 3, 7, 6, 2, 1], [None, 5, 6, 1, 1, 2, 6])


def test_random_24():
    check_copy([7, 3, 5, 6, 2, 4, 4], [3, 3, 5, 5, 6, 2, 6])


def test_random_25():
    check_copy([4, 1, 3, 1, 9], [0, 3, 4, 1, 1])


def test_every_call_starts_fresh():
    tests = [test_example, test_to_itself, test_both_to_the_same, test_equal_values, test_no_links,
             test_forwards, test_to_the_second_of_equals, test_one_node_without_a_link,
             test_everyone_to_the_first, test_everyone_to_the_last, test_everyone_to_itself,
             test_equal_values_crosswise, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
