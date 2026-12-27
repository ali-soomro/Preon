# Copy List with Random Pointer
#
# Besides next, every node of this linked list has random, which leads to any node of
# the list, or None. Copy the whole list. The copy must consist of new nodes only, so
# its random links lead to new nodes too. Return its first node. The original must
# stay as it is.
#
# https://leetcode.com/problems/copy-list-with-random-pointer
# Press Cmd+B to run the tests, which are in tests/test_copy_list_with_random_pointer.py.


class Node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


def copy_list(head):
    copies, node = [], head
    while node:
        copies.append(Node(node.val)); node.val = len(copies) - 1; node = node.next
    node = head
    for copy, after in zip(copies, copies[1:] + [None]):
        copy.next, copy.random = after, node.random and copies[node.random.val]; node = node.next
    return copies[0]
