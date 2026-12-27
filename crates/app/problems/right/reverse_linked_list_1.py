# Reverse Linked List
#
# Turn the linked list around, and return its new first node. An empty list is None.
#
# 1 -> 2 -> 3 becomes 3 -> 2 -> 1
#
# https://leetcode.com/problems/reverse-linked-list
# Press Cmd+B to run the tests, which are in tests/test_reverse_linked_list.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse(head, prev=None):
    if not head: return prev
    n = head.next; head.next = prev
    return reverse(n, head)
