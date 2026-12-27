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
    a, b = first, second
    vals = []
    while a or b:
        if not b or (a and a.val <= b.val):
            vals.append(a.val); a = a.next
        else:
            vals.append(b.val); b = b.next
    head = tail = ListNode(vals[0])
    for v in vals[1:]:
        tail.next = ListNode(v); tail = tail.next
    return head
