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


known = {}

def copy_list(head):
    if not head: return None
    def copy(old):
        if not old: return None
        if old not in known:
            known[old] = Node(old.val)
            known[old].next = copy(old.next)
            known[old].random = copy(old.random)
        return known[old]
    known[head] = Node(head.val)
    known[head].next = copy(head.next)
    known[head].random = copy(head.random)
    return known[head]
