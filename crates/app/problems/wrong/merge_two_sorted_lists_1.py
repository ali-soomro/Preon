# Merge Two Sorted Lists
#
# Both linked lists are already in order. Join them into one list that's in order too,
# and return its first node. Either list can be empty (None).
#
# 1 -> 2 -> 4 and 1 -> 3 -> 4 gives 1 -> 1 -> 2 -> 3 -> 4 -> 4
#
# https://leetcode.com/problems/merge-two-sorted-lists
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge(first, second):
    if first is None:
        return second
    if first.val <= second.val:
        head, first = first, first.next
    else:
        head, second = second, second.next
    tail = head
    while first and second:
        if first.val <= second.val:
            tail.next, first = first, first.next
        else:
            tail.next, second = second, second.next
        tail = tail.next
    tail.next = first or second
    return head


# ---- Tests ----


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
