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
    small = big = None
    while head:
        if head.val < x: small = ListNode(head.val, small)
        else: big = ListNode(head.val, big)
        head = head.next
    if not small: return big
    node = small
    while node.next: node = node.next
    node.next = big
    return small
