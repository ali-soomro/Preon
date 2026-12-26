# Copy List with Random Pointer
#
# Besides next, every node of this linked list has random, which leads to any node of
# the list, or None. Copy the whole list. The copy must consist of new nodes only, so
# its random links lead to new nodes too. Return its first node. The original must
# stay as it is.
#
# https://leetcode.com/problems/copy-list-with-random-pointer
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def check_copy(values, links):
    # links has the position that each node's random leads to.
    nodes = [Node(value) for value in values]
    for node, after, link in zip(nodes, nodes[1:] + [None], links):
        node.next = after
        node.random = None if link is None else nodes[link]
    copy, copies = copy_list(nodes[0]), []
    while copy:
        assert copy not in nodes, "part of the answer is an original node, not a copy"
        copies.append(copy)
        assert len(copies) <= len(nodes), "the copy is too long"
        copy = copy.next
    assert [node.val for node in copies] == values
    for i, (node, link) in enumerate(zip(copies, links)):
        expected = None if link is None else copies[link]
        assert node.random is expected, f"random is wrong in the copy at position {i}"
    for node, after, link in zip(nodes, nodes[1:] + [None], links):
        assert node.next is after and node.random is (None if link is None else nodes[link]), "the original was changed"


def test_example():
    check_copy([7, 13, 11, 10, 1], [None, 0, 4, 2, 0])


def test_to_itself():
    check_copy([1], [0])


def test_both_to_the_same():
    check_copy([1, 2], [1, 1])


def test_equal_values():
    check_copy([3, 3, 3], [None, 0, None])


def test_no_links():
    check_copy([1, 2, 3], [None, None, None])


def test_forwards():
    check_copy([1, 2, 3, 4], [3, 2, 1, None])


def test_to_the_second_of_equals():
    check_copy([3, 3], [1, None])
