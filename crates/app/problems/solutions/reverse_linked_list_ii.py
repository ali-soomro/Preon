# Reverse Linked List II
#
# Turn around only the part of the list from position left to position right, both
# included. Here positions count from 1. Return the first node of the list.
#
# 1 -> 2 -> 3 -> 4 -> 5 from 2 to 4 gives 1 -> 4 -> 3 -> 2 -> 5
#
# https://leetcode.com/problems/reverse-linked-list-ii
# Press Cmd+B to run the tests, which are in tests/test_reverse_linked_list_ii.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_part(head, left, right):
    start = before = ListNode(0, head)
    for _ in range(left - 1): before = before.next
    node = before.next
    for _ in range(right - left):
        moved = node.next; node.next = moved.next
        moved.next = before.next; before.next = moved
    return start.next
