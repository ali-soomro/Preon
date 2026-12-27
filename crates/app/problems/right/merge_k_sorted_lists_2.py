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
    import heapq
    h = [(l.val, i, l) for i, l in enumerate(lists) if l]; heapq.heapify(h); d = t = ListNode()
    while h:
        v, i, n = heapq.heappop(h); t.next = n; t = n
        if n.next: heapq.heappush(h, (n.next.val, i, n.next))
    return d.next
