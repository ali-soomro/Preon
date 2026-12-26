# Reverse Linked List
#
# Turn the linked list around, and return its new first node. An empty list is None.
#
# 1 -> 2 -> 3 becomes 3 -> 2 -> 1
#
# https://leetcode.com/problems/reverse-linked-list
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse(head):
    if head.next is None:
        return head
    new = reverse(head.next)
    head.next.next = head
    head.next = None
    return new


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
    assert values(reverse(linked(1, 2, 3, 4, 5))) == [5, 4, 3, 2, 1]


def test_two_nodes():
    assert values(reverse(linked(1, 2))) == [2, 1]


def test_one_node():
    assert values(reverse(linked(7))) == [7]


def test_longer():
    assert values(reverse(linked(*range(500)))) == list(range(499, -1, -1))


def test_empty_or_not():
    assert values(reverse(linked(1, 2))) == [2, 1]
    assert reverse(None) is None
