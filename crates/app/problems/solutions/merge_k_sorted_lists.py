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
    items = []
    for node in lists:
        while node: items.append(node); node = node.next
    items.sort(key=lambda n: n.val)
    for a, b in zip(items, items[1:] + [None]): a.next = b
    return items[0] if items else None
