# Middle of the Linked List
#
# Return the node in the middle of the linked list. If there are two, return the
# second one.
#
# 1 -> 2 -> 3 -> 4 gives the node with 3
#
# https://leetcode.com/problems/middle-of-the-linked-list
# Press Cmd+B to run the tests, which are in tests/test_middle_of_the_linked_list.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def middle(head):
    slow = fast = head
    while fast and fast.next: slow, fast = slow.next, fast.next.next
    return slow
