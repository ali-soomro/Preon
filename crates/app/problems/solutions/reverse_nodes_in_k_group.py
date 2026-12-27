# Reverse Nodes in k-Group
#
# Turn around the first k nodes, then the next k, and so on. If fewer than k are left
# at the end, they stay in their order. Move the nodes themselves instead of changing
# their values. Return the first node.
#
# 1 -> 2 -> 3 -> 4 -> 5 with k = 2 gives 2 -> 1 -> 4 -> 3 -> 5
#
# https://leetcode.com/problems/reverse-nodes-in-k-group
# Press Cmd+B to run the tests, which are in tests/test_reverse_nodes_in_k_group.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_groups(head, k):
    start = before = ListNode(0, head)
    while True:
        end = before
        for _ in range(k):
            end = end.next
            if not end: return start.next
        node = before.next
        for _ in range(k - 1):
            moved = node.next; node.next = moved.next
            moved.next = before.next; before.next = moved
        before = node
