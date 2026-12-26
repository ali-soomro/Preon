# Remove Nth Node from End of List
#
# Remove the n-th node counted from the end, where 1 is the last. Return the first
# node of what's left, or None if nothing is. Try to go through the list only once.
#
# 1 -> 2 -> 3 -> 4 -> 5 and 2 gives 1 -> 2 -> 3 -> 5
#
# https://leetcode.com/problems/remove-nth-node-from-end-of-list
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def remove_from_end(head, n):
    slow = fast = head
    for _ in range(n): fast = fast.next
    if not fast: return head
    while fast.next: slow, fast = slow.next, fast.next
    slow.next = slow.next.next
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
    assert values(remove_from_end(linked(1, 2, 3, 4, 5), 2)) == [1, 2, 3, 5]


def test_the_first():
    assert values(remove_from_end(linked(1, 2), 2)) == [2]


def test_the_last():
    assert values(remove_from_end(linked(1, 2), 1)) == [1]


def test_the_middle():
    assert values(remove_from_end(linked(1, 2, 3), 2)) == [1, 3]


def test_until_nothing_is_left():
    head = remove_from_end(linked(1, 2), 1)
    assert values(head) == [1]
    assert remove_from_end(head, 1) is None
