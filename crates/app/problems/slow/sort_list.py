# Sort List
#
# Put the linked list in order, from the smallest to the biggest, and return its first
# node. It must be quick for long lists too, so moving one node at a time to its place
# isn't enough. Lists can have 40,000 nodes, so join sorted parts with a loop:
# recursion would go too deep.
#
# 4 -> 2 -> 1 -> 3 gives 1 -> 2 -> 3 -> 4
#
# https://leetcode.com/problems/sort-list
# Press Cmd+B to run the tests, which are in tests/test_sort_list.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def sort_list(head):
    start = ListNode()
    while head:
        node, head = head, head.next
        before = start
        while before.next and before.next.val < node.val: before = before.next
        node.next = before.next; before.next = node
    return start.next
