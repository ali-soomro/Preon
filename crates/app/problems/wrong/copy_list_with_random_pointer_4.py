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
    olds=[];n=head
    while n: olds.append(n); n=n.next
    vals=[o.val for o in olds]; new=[Node(v) for v in vals]
    for i,o in enumerate(olds):
        if i+1<len(new): new[i].next=new[i+1]
        if o.random: new[i].random=new[vals.index(o.random.val)]
    return new[0]
