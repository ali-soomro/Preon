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
    if not first and not second:
        return ListNode()
    if not first: return second
    if not second: return first
    if first.val <= second.val:
        first.next = merge(first.next, second) if first.next or second else None
        return first
    second.next = merge(first, second.next)
    return second
