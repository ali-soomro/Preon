# Rotate List
#
# Move every node k places to the right. Nodes that fall off the end come back at the
# start. Return the first node. k can be much more than the length of the list.
#
# 1 -> 2 -> 3 -> 4 -> 5 and 2 gives 4 -> 5 -> 1 -> 2 -> 3
#
# https://leetcode.com/problems/rotate-list
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def rotate_list(head, k):
    if not head: return None
    end, count = head, 1
    while end.next: end = end.next; count += 1
    end.next = head
    for _ in range(count - k % count): end = end.next
    head = end.next; end.next = None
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
    assert values(rotate_list(linked(1, 2, 3, 4, 5), 2)) == [4, 5, 1, 2, 3]


def test_more_than_the_length():
    assert values(rotate_list(linked(0, 1, 2), 4)) == [2, 0, 1]


def test_not_at_all():
    assert values(rotate_list(linked(1, 2, 3), 0)) == [1, 2, 3]


def test_full_circle():
    assert values(rotate_list(linked(1, 2), 2)) == [1, 2]


def test_one_node():
    assert values(rotate_list(linked(1), 99)) == [1]


def test_very_far():
    assert values(rotate_list(linked(1, 2, 3), 2_000_000_000)) == [2, 3, 1]


def test_empty_or_not():
    assert rotate_list(None, 3) is None
    assert values(rotate_list(linked(1, 2), 1)) == [2, 1]
