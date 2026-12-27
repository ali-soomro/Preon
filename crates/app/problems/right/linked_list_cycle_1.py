# Linked List Cycle
#
# Return True if following next from the first node would go round in a loop forever,
# and False if it reaches the end. Try to do it without remembering every node.
#
# https://leetcode.com/problems/linked-list-cycle
# Press Cmd+B to run the tests, which are in tests/test_linked_list_cycle.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
