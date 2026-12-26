# Linked List Cycle
#
# Return True if following next from the first node would go round in a loop forever,
# and False if it reaches the end. Try to do it without remembering every node.
#
# https://leetcode.com/problems/linked-list-cycle
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head):
    node = head.next if head else None
    seen = 0
    while node and seen < 100000:
        if node is head:
            return True
        node = node.next
        seen += 1
    return False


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
    head = linked(3, 2, 0, -4)
    head.next.next.next.next = head.next
    assert has_cycle(head) == True


def test_no_loop():
    assert has_cycle(linked(1, 2, 3)) == False


def test_to_itself():
    head = linked(1)
    head.next = head
    assert has_cycle(head) == True


def test_one_node():
    assert has_cycle(linked(1)) == False


def test_empty():
    assert has_cycle(None) == False


def test_equal_values():
    assert has_cycle(linked(1, 1, 1, 1)) == False


def test_long_without_a_loop():
    assert has_cycle(linked(*range(20_000))) == False
