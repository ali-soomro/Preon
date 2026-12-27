# Remove Duplicates from Sorted List II
#
# The list is in order. Remove every value that appears more than once completely, so
# that only the values that were there once are left. Return the first node, or None
# if nothing is left.
#
# 1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 5 gives 1 -> 2 -> 5
#
# https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii
# Press Cmd+B to run the tests, which are in tests/test_remove_duplicates_from_sorted_list_ii.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def drop_repeated(head):
    dummy=ListNode(0); tail=dummy; prev=dummy; cur=head
    while cur:
        nx=cur.next
        if cur.val!=prev.val and (not nx or nx.val!=cur.val): tail.next=cur; tail=cur
        prev=cur; cur=nx
    tail.next=None
    return dummy.next
