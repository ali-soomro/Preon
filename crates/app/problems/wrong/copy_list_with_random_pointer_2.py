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
    copies, node = {}, head
    while node: copies[node.val] = Node(node.val); node = node.next
    node = head
    while node:
        copies[node.val].next = copies[node.next.val] if node.next else None
        copies[node.val].random = copies[node.random.val] if node.random else None
        node = node.next
    return copies[head.val]
