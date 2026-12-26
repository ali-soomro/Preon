# Merge k Sorted Lists
#
# You get a list of linked lists, each of them in order. Join them all into one linked
# list that's in order, and return its first node, or None if there's nothing in them.
# Some of them can be empty (None).
#
# https://leetcode.com/problems/merge-k-sorted-lists
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_all(lists):
    lists = [l for l in lists if l]; d = t = ListNode()
    while lists:
        i = min(range(len(lists)), key=lambda i: lists[i].val)
        t.next = lists[i]; t = t.next; lists[i] = lists[i].next
        if not lists[i]: lists.pop(i)
    t.next = None
    return d.next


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
