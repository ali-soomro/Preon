# Middle of the Linked List
#
# Return the node in the middle of the linked list. If there are two, return the
# second one.
#
# 1 -> 2 -> 3 -> 4 gives the node with 3
#
# https://leetcode.com/problems/middle-of-the-linked-list
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def middle(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    new = None
    for v in reversed(vals[len(vals) // 2:]):
        new = ListNode(v, new)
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
    assert values(middle(linked(1, 2, 3, 4, 5))) == [3, 4, 5]


def test_even_length():
    assert values(middle(linked(1, 2, 3, 4, 5, 6))) == [4, 5, 6]


def test_one_node():
    assert values(middle(linked(1))) == [1]


def test_two_nodes():
    assert values(middle(linked(1, 2))) == [2]


def test_the_node_itself():
    head = linked(1, 2, 3)
    assert middle(head) is head.next
