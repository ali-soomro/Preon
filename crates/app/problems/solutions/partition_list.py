# Partition List
#
# Put all nodes smaller than x before the others. Within both parts, the nodes keep
# the order they had. Return the first node.
#
# 1 -> 4 -> 3 -> 2 -> 5 -> 2 with x = 3 gives 1 -> 2 -> 2 -> 4 -> 3 -> 5
#
# https://leetcode.com/problems/partition-list
# Press Cmd+B to run the tests, which are in tests/test_partition_list.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def partition(head, x):
    small = a = ListNode(); big = b = ListNode()
    while head:
        if head.val < x: a.next = head; a = head
        else: b.next = head; b = head
        head = head.next
    b.next = None; a.next = big.next
    return small.next
