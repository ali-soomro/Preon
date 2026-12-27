# Merge Two Sorted Lists
#
# Both linked lists are already in order. Join them into one list that's in order too,
# and return its first node. Either list can be empty (None).
#
# 1 -> 2 -> 4 and 1 -> 3 -> 4 gives 1 -> 1 -> 2 -> 3 -> 4 -> 4
#
# https://leetcode.com/problems/merge-two-sorted-lists
# Press Cmd+B to run the tests, which are in tests/test_merge_two_sorted_lists.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge(first, second):
    if first is None:
        return second
    if first.val <= second.val:
        head, first = first, first.next
    else:
        head, second = second, second.next
    tail = head
    while first and second:
        if first.val <= second.val:
            tail.next, first = first, first.next
        else:
            tail.next, second = second, second.next
        tail = tail.next
    tail.next = first or second
    return head
