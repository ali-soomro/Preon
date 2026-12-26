# Add Two Numbers
#
# Each linked list is a number with its digits backwards, so 342 is 2 -> 4 -> 3. Add
# the two numbers, and return the sum as a list of the same kind.
#
# 2 -> 4 -> 3 and 5 -> 6 -> 4 gives 7 -> 0 -> 8, because 342 + 465 = 807
#
# https://leetcode.com/problems/add-two-numbers
# Press Cmd+B to run the tests.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def add(first, second):
    start = end = ListNode(); carry = 0
    while first and second:
        carry += first.val + second.val; first = first.next; second = second.next
        end.next = ListNode(carry % 10); end = end.next; carry //= 10
    end.next = first or second or (ListNode(carry) if carry else None)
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
    assert values(add(linked(2, 4, 3), linked(5, 6, 4))) == [7, 0, 8]


def test_zeros():
    assert values(add(linked(0), linked(0))) == [0]


def test_one_more_digit():
    assert values(add(linked(5), linked(5))) == [0, 1]


def test_carrying_on():
    assert values(add(linked(9, 9, 9, 9, 9, 9, 9), linked(9, 9, 9, 9))) == [8, 9, 9, 9, 0, 0, 0, 1]


def test_different_lengths():
    assert values(add(linked(1, 8), linked(0))) == [1, 8]


def test_second_is_longer():
    assert values(add(linked(1), linked(9, 9))) == [0, 0, 1]


def test_nothing_to_carry():
    assert values(add(linked(1), linked(2, 3))) == [3, 3]
