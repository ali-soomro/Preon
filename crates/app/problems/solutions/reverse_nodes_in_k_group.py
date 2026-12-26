# Reverse Nodes in k-Group
#
# Turn around the first k nodes, then the next k, and so on. If fewer than k are left
# at the end, they stay in their order. Move the nodes themselves instead of changing
# their values. Return the first node.
#
# 1 -> 2 -> 3 -> 4 -> 5 with k = 2 gives 2 -> 1 -> 4 -> 3 -> 5
#
# https://leetcode.com/problems/reverse-nodes-in-k-group
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_groups(head, k):
    start = before = ListNode(0, head)
    while True:
        end = before
        for _ in range(k):
            end = end.next
            if not end: return start.next
        node = before.next
        for _ in range(k - 1):
            moved = node.next; node.next = moved.next
            moved.next = before.next; before.next = moved
        before = node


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
    assert values(reverse_groups(linked(1, 2, 3, 4, 5), 2)) == [2, 1, 4, 3, 5]


def test_two_left_over():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5), 3)) == [3, 2, 1, 4, 5]


def test_nothing_left_over():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5, 6), 3)) == [3, 2, 1, 6, 5, 4]


def test_groups_of_one():
    assert values(reverse_groups(linked(1, 2, 3), 1)) == [1, 2, 3]


def test_one_group():
    assert values(reverse_groups(linked(1, 2, 3), 3)) == [3, 2, 1]


def test_three_groups():
    assert values(reverse_groups(linked(1, 2, 3, 4, 5, 6), 2)) == [2, 1, 4, 3, 6, 5]


def test_nodes_move_instead_of_values():
    head = linked(1, 2)
    second = head.next
    assert reverse_groups(head, 2) is second
