# Rotate List
#
# Move every node k places to the right. Nodes that fall off the end come back at the
# start. Return the first node. k can be much more than the length of the list.
#
# 1 -> 2 -> 3 -> 4 -> 5 and 2 gives 4 -> 5 -> 1 -> 2 -> 3
#
# https://leetcode.com/problems/rotate-list
# Press Cmd+B to run the tests, which are in tests/test_rotate_list.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def rotate_list(head, k):
    if not head: return None
    end, count = head, 1
    while end.next: end = end.next; count += 1
    end.next = head
    for _ in range(count - k % count): end = end.next
    head = end.next; end.next = None
    return head
