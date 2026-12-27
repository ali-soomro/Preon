# Tests for linked_list_cycle.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from linked_list_cycle import ListNode, has_cycle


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


def looped(items, back_to):
    # The last node leads back to the one at this position, or nowhere if it's -1.
    nodes = [ListNode(item) for item in items]
    for node, after in zip(nodes, nodes[1:]):
        node.next = after
    nodes[-1].next = nodes[back_to] if back_to >= 0 else None
    return nodes[0]


def test_example():
    head = linked(3, 2, 0, -4)
    head.next.next.next.next = head.next
    assert has_cycle(head) == True


def test_no_loop():
    assert has_cycle(linked(1, 2, 3)) == False


def test_to_itself():
    head = linked(1)
    head.next = head
    assert has_cycle(head) == True


def test_one_node():
    assert has_cycle(linked(1)) == False


def test_empty():
    assert has_cycle(None) == False


def test_equal_values():
    assert has_cycle(linked(1, 1, 1, 1)) == False


def test_long_without_a_loop():
    assert has_cycle(linked(*range(20_000))) == False


def test_two_nodes_in_a_loop():
    assert has_cycle(looped([1, 2], 0)) == True


def test_only_the_last_one_loops():
    assert has_cycle(looped([1, 2, 3, 4], 3)) == True


def test_long_loop():
    assert has_cycle(looped(list(range(20_000)), 10_000)) == True


def test_random_1():
    assert has_cycle(looped([-2, -8, 6, -8, -6, 6], 0)) == True


def test_random_2():
    assert has_cycle(looped([0, 8, -7, -9, 6, -2], 5)) == True


def test_random_3():
    assert has_cycle(looped([7, 0, 0, -6, -5, -6, 9, 1], 0)) == True


def test_random_4():
    assert has_cycle(looped([7, -2, 0], 2)) == True


def test_random_5():
    assert has_cycle(looped([7, -2, -3, -4, -7, -6, -9, -2], 5)) == True


def test_random_6():
    assert has_cycle(looped([1, 9], 0)) == True


def test_random_7():
    assert has_cycle(looped([4, -8, -8, -8, 0, 4], 2)) == True


def test_random_8():
    assert has_cycle(looped([7, 4], 0)) == True


def test_random_9():
    assert has_cycle(looped([8, -8, 6, -4, 2, 8, 7], 3)) == True


def test_random_10():
    assert has_cycle(looped([8, 8, 0, -5, -2, 1], -1)) == False


def test_random_11():
    assert has_cycle(looped([8, 7, 4, 6, -3, 6], -1)) == False


def test_random_12():
    assert has_cycle(looped([-2, 0, -6, 8], -1)) == False


def test_random_13():
    assert has_cycle(looped([-5, 3, -4, 9, 0, -5, -4, -7], -1)) == False


def test_random_14():
    assert has_cycle(looped([-9, -7], 0)) == True


def test_random_15():
    assert has_cycle(looped([-9, 5, -5], -1)) == False


def test_random_16():
    assert has_cycle(looped([-2, -4, -5, 8, 5, -3, -1, -5], -1)) == False


def test_random_17():
    assert has_cycle(looped([8, -4, 7, 6, 2, -4], -1)) == False


def test_random_18():
    assert has_cycle(looped([0, 8, -1, -3, -3, 4], -1)) == False


def test_random_19():
    assert has_cycle(looped([8, -1, 5, -6, 3], -1)) == False


def test_random_20():
    assert has_cycle(looped([-2, -7, 1, 7, 4, 8], -1)) == False


def test_random_21():
    assert has_cycle(looped([3, -7, -8, -2, -6, 9, 0, 5], -1)) == False


def test_random_22():
    assert has_cycle(looped([5, 5, 2, 6, 8, 6], -1)) == False


def test_random_23():
    assert has_cycle(looped([-5, 9, -1, 2, -2, -7, 7], -1)) == False


def test_random_24():
    assert has_cycle(looped([-9, 7, 4, -3, 3, 2], 3)) == True


def test_random_25():
    assert has_cycle(looped([-4, 2], 0)) == True


def test_every_call_starts_fresh():
    tests = [test_example, test_no_loop, test_to_itself, test_one_node, test_empty, test_equal_values,
             test_two_nodes_in_a_loop, test_only_the_last_one_loops, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
