# Remove Duplicates from Sorted List II
#
# The list is in order. Remove every value that appears more than once completely, so
# that only the values that were there once are left. Return the first node, or None
# if nothing is left.
#
# 1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 5 gives 1 -> 2 -> 5
#
# https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def drop_repeated(head):
    start = before = ListNode(0, head)
    while before.next:
        node = before.next
        if node.next and node.next.val == node.val:
            while node and node.val == before.next.val: node = node.next
            before.next = node
        else: before = node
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
