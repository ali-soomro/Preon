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
    lists = [l for l in lists if l]; d = t = ListNode()
    while lists:
        i = min(range(len(lists)), key=lambda i: lists[i].val)
        t.next = lists[i]; t = t.next; lists[i] = lists[i].next
        if not lists[i]: lists.pop(i)
    t.next = None
    return d.next
