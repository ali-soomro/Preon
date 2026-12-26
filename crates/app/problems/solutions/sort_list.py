# Sort List
#
# Put the linked list in order, from the smallest to the biggest, and return its first
# node. It must be quick for long lists too, so moving one node at a time to its place
# isn't enough. Lists can have 40,000 nodes, so join sorted parts with a loop:
# recursion would go too deep.
#
# 4 -> 2 -> 1 -> 3 gives 1 -> 2 -> 3 -> 4
#
# https://leetcode.com/problems/sort-list
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def sort_list(head):
    if not head or not head.next: return head
    slow, fast = head, head.next
    while fast and fast.next: slow, fast = slow.next, fast.next.next
    second = slow.next; slow.next = None
    a, b = sort_list(head), sort_list(second)
    start = end = ListNode()
    while a and b:
        if a.val <= b.val: end.next = a; a = a.next
        else: end.next = b; b = b.next
        end = end.next
    end.next = a or b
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
    assert values(sort_list(linked(4, 2, 1, 3))) == [1, 2, 3, 4]


def test_negative_numbers():
    assert values(sort_list(linked(-1, 5, 3, 4, 0))) == [-1, 0, 3, 4, 5]


def test_equal_numbers():
    assert values(sort_list(linked(2, 1, 2, 1))) == [1, 1, 2, 2]


def test_one_node():
    assert values(sort_list(linked(1))) == [1]


def test_already_in_order():
    assert values(sort_list(linked(1, 2, 3))) == [1, 2, 3]


def test_long_list():
    numbers = [i * 7_919 % 40_009 for i in range(40_009)]
    assert values(sort_list(linked(*numbers))) == list(range(40_009))
