# Populating Next Right Pointers in Each Node II
#
# Every node also has next, which is None at first. Make it lead to the node directly
# to its right on the same level, even if that one has another parent or there's a gap
# between them. For the last node of a level it stays None. Return the root.
#
# https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii
# Press Cmd+B to run the tests, which are in tests/test_populating_next_right_pointers_in_each_node_ii.py.


class Node:
    def __init__(self, val, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


def connect(root):
    if root:
        if root.left: root.left.next = root.right
        if root.right and root.next: root.right.next = root.next.left
        connect(root.left); connect(root.right)
    return root
