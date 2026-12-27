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


def partition(h,x):
    if not h: return h
    a=h; n=h
    while n:
        if n.val<x: a.val,n.val=n.val,a.val; a=a.next
        n=n.next
    return h
