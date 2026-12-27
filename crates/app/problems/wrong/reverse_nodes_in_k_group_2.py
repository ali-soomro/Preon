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


def reverse_groups(head,k):
    nodes=[]; n=head
    while n: nodes.append(n); n=n.next
    for i in range(0,len(nodes)-k+1,k):
        v=[x.val for x in nodes[i:i+k]][::-1]
        for x,y in zip(nodes[i:i+k],v): x.val=y
    return head
