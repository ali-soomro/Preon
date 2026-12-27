# Merge k Sorted Lists
#
# You get a list of linked lists, each of them in order. Join them all into one linked
# list that's in order, and return its first node, or None if there's nothing in them.
# Some of them can be empty (None).
#
# https://leetcode.com/problems/merge-k-sorted-lists
# Press Cmd+B to run the tests, which are in tests/test_merge_k_sorted_lists.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_all(lists):
    vals = []
    for n in lists:
        while n and n.val is not None:
            if n.val: vals.append(n.val)
            n = n.next
    head = None
    for v in sorted(vals, reverse=True):
        head = ListNode(v, head)
    return head
