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
    lists = [l for l in lists if l]
    def two(a, b):
        d = t = ListNode()
        while a and b:
            if a.val < b.val: t.next, a = a, a.next
            else: t.next, b = b, b.next
            t = t.next
        t.next = a or b
        return d.next
    if not lists: return None
    while len(lists) > 1:
        lists = [two(lists[i], lists[i + 1] if i + 1 < len(lists) else None) for i in range(0, len(lists), 2)]
    return lists[0]
