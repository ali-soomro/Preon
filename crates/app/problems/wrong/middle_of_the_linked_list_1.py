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
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    new = None
    for v in reversed(vals[len(vals) // 2:]):
        new = ListNode(v, new)
    return new
