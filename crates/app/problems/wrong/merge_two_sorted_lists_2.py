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
    a, b = first, second
    vals = []
    while a or b:
        if not b or (a and a.val <= b.val):
            vals.append(a.val); a = a.next
        else:
            vals.append(b.val); b = b.next
    head = tail = ListNode(vals[0])
    for v in vals[1:]:
        tail.next = ListNode(v); tail = tail.next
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
