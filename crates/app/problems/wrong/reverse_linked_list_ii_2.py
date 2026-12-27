# Reverse Linked List II
#
# Turn around only the part of the list from position left to position right, both
# included. Here positions count from 1. Return the first node of the list.
#
# 1 -> 2 -> 3 -> 4 -> 5 from 2 to 4 gives 1 -> 4 -> 3 -> 2 -> 5
#
# https://leetcode.com/problems/reverse-linked-list-ii
# Press Cmd+B to run the tests, which are in tests/test_reverse_linked_list_ii.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_part(h,l,r):
    d=ListNode(0,h); p=d
    for _ in range(l-1): p=p.next
    c=p.next
    for _ in range(r-l): m=c.next; c.next=m.next; m.next=p.next; p.next=m
    return h
