# Remove Nth Node from End of List
#
# Remove the n-th node counted from the end, where 1 is the last. Return the first
# node of what's left, or None if nothing is. Try to go through the list only once.
#
# 1 -> 2 -> 3 -> 4 -> 5 and 2 gives 1 -> 2 -> 3 -> 5
#
# https://leetcode.com/problems/remove-nth-node-from-end-of-list
# Press Cmd+B to run the tests, which are in tests/test_remove_nth_node_from_end_of_list.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def remove_from_end(head, n):
    slow = fast = head
    for _ in range(n): fast = fast.next
    if not fast: return head
    while fast.next: slow, fast = slow.next, fast.next
    slow.next = slow.next.next
    return head
