# Partition List
#
# Put all nodes smaller than x before the others. Within both parts, the nodes keep
# the order they had. Return the first node.
#
# 1 -> 4 -> 3 -> 2 -> 5 -> 2 with x = 3 gives 1 -> 2 -> 2 -> 4 -> 3 -> 5
#
# https://leetcode.com/problems/partition-list
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def partition(head, x):
    small = big = None
    while head:
        if head.val < x: small = ListNode(head.val, small)
        else: big = ListNode(head.val, big)
        head = head.next
    if not small: return big
    node = small
    while node.next: node = node.next
    node.next = big
    return small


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
    assert values(partition(linked(1, 4, 3, 2, 5, 2), 3)) == [1, 2, 2, 4, 3, 5]


def test_two_nodes():
    assert values(partition(linked(2, 1), 2)) == [1, 2]


def test_equal_isnt_smaller():
    assert values(partition(linked(3, 1, 3), 3)) == [1, 3, 3]


def test_order_is_kept():
    assert values(partition(linked(5, 1, 4, 0), 3)) == [1, 0, 5, 4]


def test_all_smaller():
    assert values(partition(linked(2, 1), 9)) == [2, 1]


def test_none_smaller():
    assert values(partition(linked(6, 5), 1)) == [6, 5]
