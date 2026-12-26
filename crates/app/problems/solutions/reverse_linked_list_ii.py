# Reverse Linked List II
#
# Turn around only the part of the list from position left to position right, both
# included. Here positions count from 1. Return the first node of the list.
#
# 1 -> 2 -> 3 -> 4 -> 5 from 2 to 4 gives 1 -> 4 -> 3 -> 2 -> 5
#
# https://leetcode.com/problems/reverse-linked-list-ii
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_part(head, left, right):
    start = before = ListNode(0, head)
    for _ in range(left - 1): before = before.next
    node = before.next
    for _ in range(right - left):
        moved = node.next; node.next = moved.next
        moved.next = before.next; before.next = moved
    return start.next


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
    assert values(reverse_part(linked(1, 2, 3, 4, 5), 2, 4)) == [1, 4, 3, 2, 5]


def test_all_of_it():
    assert values(reverse_part(linked(1, 2, 3), 1, 3)) == [3, 2, 1]


def test_from_the_start():
    assert values(reverse_part(linked(1, 2, 3), 1, 2)) == [2, 1, 3]


def test_to_the_end():
    assert values(reverse_part(linked(1, 2, 3), 2, 3)) == [1, 3, 2]


def test_one_node():
    assert values(reverse_part(linked(5), 1, 1)) == [5]


def test_nothing_to_turn():
    assert values(reverse_part(linked(1, 2, 3), 2, 2)) == [1, 2, 3]
