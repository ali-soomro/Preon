# Top Interview 150: linked lists, trees, graphs and tries.
from build import P

P("add-two-numbers", "add(first, second)", """
Each linked list is a number with its digits backwards, so 342 is 2 -> 4 -> 3. Add the two numbers, and return the sum as a list of the same kind.
2 -> 4 -> 3 and 5 -> 6 -> 4 gives 7 -> 0 -> 8, because 342 + 465 = 807
""", """
example: values(add(linked(2, 4, 3), linked(5, 6, 4))) == [7, 0, 8]
zeros: values(add(linked(0), linked(0))) == [0]
one_more_digit: values(add(linked(5), linked(5))) == [0, 1]
carrying_on: values(add(linked(9, 9, 9, 9, 9, 9, 9), linked(9, 9, 9, 9))) == [8, 9, 9, 9, 0, 0, 0, 1]
different_lengths: values(add(linked(1, 8), linked(0))) == [1, 8]
second_is_longer: values(add(linked(1), linked(9, 9))) == [0, 0, 1]
nothing_to_carry: values(add(linked(1), linked(2, 3))) == [3, 3]
""", """
start = end = ListNode(); carry = 0
while first or second or carry:
    if first: carry += first.val; first = first.next
    if second: carry += second.val; second = second.next
    end.next = ListNode(carry % 10); end = end.next; carry //= 10
return start.next
""", uses="list",
  wrong=["start = end = ListNode(); carry = 0\nwhile first or second:\n    if first: carry += first.val; first = first.next\n    if second: carry += second.val; second = second.next\n    end.next = ListNode(carry % 10); end = end.next; carry //= 10\nreturn start.next",
         "start = end = ListNode(); carry = 0\nwhile first and second:\n    carry += first.val + second.val; first = first.next; second = second.next\n    end.next = ListNode(carry % 10); end = end.next; carry //= 10\nend.next = first or second or (ListNode(carry) if carry else None)\nreturn start.next"])

P("copy-list-with-random-pointer", "copy_list(head)", """
Besides next, every node of this linked list has random, which leads to any node of the list, or None. Copy the whole list. The copy must consist of new nodes only, so its random links lead to new nodes too. Return its first node. The original must stay as it is.
""", """
example: check_copy([7, 13, 11, 10, 1], [None, 0, 4, 2, 0])
to_itself: check_copy([1], [0])
both_to_the_same: check_copy([1, 2], [1, 1])
equal_values: check_copy([3, 3, 3], [None, 0, None])
no_links: check_copy([1, 2, 3], [None, None, None])
forwards: check_copy([1, 2, 3, 4], [3, 2, 1, None])
to_the_second_of_equals: check_copy([3, 3], [1, None])
""", """
copies, node = {None: None}, head
while node: copies[node] = Node(node.val); node = node.next
for node, copy in copies.items():
    if node: copy.next, copy.random = copies[node.next], copies[node.random]
return copies[head]
""", before="""
class Node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random
""", helpers="""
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
    for node, value, after, link in zip(nodes, values, nodes[1:] + [None], links):
        assert node.val == value and node.next is after and node.random is (None if link is None else nodes[link]), "the original was changed"
    again = copy_list(nodes[0])
    for _ in nodes:
        assert again not in copies and again.random not in copies, "a second copy of the same list has nodes of the first one"
        again = again.next
""", wrong=["copies, node = {None: None}, head\nwhile node: copies[node] = Node(node.val); node = node.next\nfor node, copy in copies.items():\n    if node: copy.next, copy.random = copies[node.next], node.random\nreturn copies[head]",
            "copies, node = {}, head\nwhile node: copies[node.val] = Node(node.val); node = node.next\nnode = head\nwhile node:\n    copies[node.val].next = copies[node.next.val] if node.next else None\n    copies[node.val].random = copies[node.random.val] if node.random else None\n    node = node.next\nreturn copies[head.val]",
            "copies, node = [], head\nwhile node:\n    copies.append(Node(node.val)); node.val = len(copies) - 1; node = node.next\nnode = head\nfor copy, after in zip(copies, copies[1:] + [None]):\n    copy.next, copy.random = after, node.random and copies[node.random.val]; node = node.next\nreturn copies[0]"])

P("reverse-linked-list-ii", "reverse_part(head, left, right)", """
Turn around only the part of the list from position left to position right, both included. Here positions count from 1. Return the first node of the list.
1 -> 2 -> 3 -> 4 -> 5 from 2 to 4 gives 1 -> 4 -> 3 -> 2 -> 5
""", """
example: values(reverse_part(linked(1, 2, 3, 4, 5), 2, 4)) == [1, 4, 3, 2, 5]
all_of_it: values(reverse_part(linked(1, 2, 3), 1, 3)) == [3, 2, 1]
from_the_start: values(reverse_part(linked(1, 2, 3), 1, 2)) == [2, 1, 3]
to_the_end: values(reverse_part(linked(1, 2, 3), 2, 3)) == [1, 3, 2]
one_node: values(reverse_part(linked(5), 1, 1)) == [5]
nothing_to_turn: values(reverse_part(linked(1, 2, 3), 2, 2)) == [1, 2, 3]
""", """
start = before = ListNode(0, head)
for _ in range(left - 1): before = before.next
node = before.next
for _ in range(right - left):
    moved = node.next; node.next = moved.next
    moved.next = before.next; before.next = moved
return start.next
""", uses="list", wrong=["start = before = ListNode(0, head)\nfor _ in range(left - 1): before = before.next\nnode = before.next\nfor _ in range(right - left):\n    moved = node.next; node.next = moved.next\n    moved.next = before.next; before.next = moved\nreturn head"])

P("reverse-nodes-in-k-group", "reverse_groups(head, k)", """
Turn around the first k nodes, then the next k, and so on. If fewer than k are left at the end, they stay in their order. Move the nodes themselves instead of changing their values. Return the first node.
1 -> 2 -> 3 -> 4 -> 5 with k = 2 gives 2 -> 1 -> 4 -> 3 -> 5
""", """
example: values(reverse_groups(linked(1, 2, 3, 4, 5), 2)) == [2, 1, 4, 3, 5]
two_left_over: values(reverse_groups(linked(1, 2, 3, 4, 5), 3)) == [3, 2, 1, 4, 5]
nothing_left_over: values(reverse_groups(linked(1, 2, 3, 4, 5, 6), 3)) == [3, 2, 1, 6, 5, 4]
groups_of_one: values(reverse_groups(linked(1, 2, 3), 1)) == [1, 2, 3]
one_group: values(reverse_groups(linked(1, 2, 3), 3)) == [3, 2, 1]
three_groups: values(reverse_groups(linked(1, 2, 3, 4, 5, 6), 2)) == [2, 1, 4, 3, 6, 5]
nodes_move_instead_of_values:
  head = linked(1, 2)
  second = head.next
  assert reverse_groups(head, 2) is second
""", """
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
""", uses="list", wrong=["start = before = ListNode(0, head)\nwhile before.next:\n    node = before.next\n    for _ in range(k - 1):\n        moved = node.next\n        if not moved: break\n        node.next = moved.next\n        moved.next = before.next; before.next = moved\n    before = node\nreturn start.next"])

P("remove-nth-node-from-end-of-list", "remove_from_end(head, n)", """
Remove the n-th node counted from the end, where 1 is the last. Return the first node of what's left, or None if nothing is. Try to go through the list only once.
1 -> 2 -> 3 -> 4 -> 5 and 2 gives 1 -> 2 -> 3 -> 5
""", """
example: values(remove_from_end(linked(1, 2, 3, 4, 5), 2)) == [1, 2, 3, 5]
the_first: values(remove_from_end(linked(1, 2), 2)) == [2]
the_last: values(remove_from_end(linked(1, 2), 1)) == [1]
the_middle: values(remove_from_end(linked(1, 2, 3), 2)) == [1, 3]
until_nothing_is_left:
  head = remove_from_end(linked(1, 2), 1)
  assert values(head) == [1]
  assert remove_from_end(head, 1) is None
""", """
start = slow = fast = ListNode(0, head)
for _ in range(n): fast = fast.next
while fast.next: slow, fast = slow.next, fast.next
slow.next = slow.next.next
return start.next
""", uses="list", wrong=["slow = fast = head\nfor _ in range(n): fast = fast.next\nif not fast: return head\nwhile fast.next: slow, fast = slow.next, fast.next\nslow.next = slow.next.next\nreturn head",
            "start = node = ListNode(0, head)\nfor _ in range(n - 1): node = node.next\nnode.next = node.next.next\nreturn start.next"])

P("remove-duplicates-from-sorted-list-ii", "drop_repeated(head)", """
The list is in order. Remove every value that appears more than once completely, so that only the values that were there once are left. Return the first node, or None if nothing is left.
1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 5 gives 1 -> 2 -> 5
""", """
example: values(drop_repeated(linked(1, 2, 3, 3, 4, 4, 5))) == [1, 2, 5]
at_the_start: values(drop_repeated(linked(1, 1, 1, 2, 3))) == [2, 3]
at_the_end: values(drop_repeated(linked(1, 2, 2))) == [1]
nothing_repeated: values(drop_repeated(linked(1, 2, 3))) == [1, 2, 3]
negative_numbers: values(drop_repeated(linked(-3, -3, -1, 0, 0, 4))) == [-1, 4]
everything_or_nothing:
  assert values(drop_repeated(linked(7))) == [7]
  assert drop_repeated(linked(7, 7, 8, 8)) is None
starts_with_zero: values(drop_repeated(linked(0, 1, 2))) == [0, 1, 2]
""", """
start = before = ListNode(0, head)
while before.next:
    node = before.next
    if node.next and node.next.val == node.val:
        while node and node.val == before.next.val: node = node.next
        before.next = node
    else: before = node
return start.next
""", uses="list", wrong=["node = head\nwhile node and node.next:\n    if node.next.val == node.val: node.next = node.next.next\n    else: node = node.next\nreturn head"])

P("rotate-list", "rotate_list(head, k)", """
Move every node k places to the right. Nodes that fall off the end come back at the start. Return the first node. k can be much more than the length of the list.
1 -> 2 -> 3 -> 4 -> 5 and 2 gives 4 -> 5 -> 1 -> 2 -> 3
""", """
example: values(rotate_list(linked(1, 2, 3, 4, 5), 2)) == [4, 5, 1, 2, 3]
more_than_the_length: values(rotate_list(linked(0, 1, 2), 4)) == [2, 0, 1]
not_at_all: values(rotate_list(linked(1, 2, 3), 0)) == [1, 2, 3]
full_circle: values(rotate_list(linked(1, 2), 2)) == [1, 2]
one_node: values(rotate_list(linked(1), 99)) == [1]
very_far: values(rotate_list(linked(1, 2, 3), 2_000_000_000)) == [2, 3, 1]
empty_or_not:
  assert rotate_list(None, 3) is None
  assert values(rotate_list(linked(1, 2), 1)) == [2, 1]
""", """
if not head: return None
end, count = head, 1
while end.next: end = end.next; count += 1
end.next = head
for _ in range(count - k % count): end = end.next
head = end.next; end.next = None
return head
""", uses="list", wrong=["if not head: return None\nend, count = head, 1\nwhile end.next: end = end.next; count += 1\nend.next = head\nfor _ in range(k % count): end = end.next\nhead = end.next; end.next = None\nreturn head"])

P("partition-list", "partition(head, x)", """
Put all nodes smaller than x before the others. Within both parts, the nodes keep the order they had. Return the first node.
1 -> 4 -> 3 -> 2 -> 5 -> 2 with x = 3 gives 1 -> 2 -> 2 -> 4 -> 3 -> 5
""", """
example: values(partition(linked(1, 4, 3, 2, 5, 2), 3)) == [1, 2, 2, 4, 3, 5]
two_nodes: values(partition(linked(2, 1), 2)) == [1, 2]
equal_isnt_smaller: values(partition(linked(3, 1, 3), 3)) == [1, 3, 3]
order_is_kept: values(partition(linked(5, 1, 4, 0), 3)) == [1, 0, 5, 4]
all_smaller: values(partition(linked(2, 1), 9)) == [2, 1]
none_smaller: values(partition(linked(6, 5), 1)) == [6, 5]
""", """
small = a = ListNode(); big = b = ListNode()
while head:
    if head.val < x: a.next = head; a = head
    else: b.next = head; b = head
    head = head.next
b.next = None; a.next = big.next
return small.next
""", uses="list", wrong=["found = []\nwhile head: found.append(head.val); head = head.next\nfor value in sorted(found, reverse=True): head = ListNode(value, head)\nreturn head",
            "small = big = None\nwhile head:\n    if head.val < x: small = ListNode(head.val, small)\n    else: big = ListNode(head.val, big)\n    head = head.next\nif not small: return big\nnode = small\nwhile node.next: node = node.next\nnode.next = big\nreturn small"])

P("same-tree", "same_tree(first, second)", """
Return True if both trees have the same shape, with the same values in the same places. Either can be empty (None).
""", """
example: same_tree(tree(1, 2, 3), tree(1, 2, 3)) == True
other_side: same_tree(tree(1, 2), tree(1, None, 2)) == False
other_values: same_tree(tree(1, 2, 1), tree(1, 1, 2)) == False
both_empty: same_tree(None, None) == True
one_empty: same_tree(tree(1), None) == False
differs_far_down: same_tree(tree(1, 2, 3, 4, 5), tree(1, 2, 3, 4, 6)) == False
one_node_more: same_tree(tree(1, 2, 3), tree(1, 2, 3, 4)) == False
other_side_same_value: same_tree(tree(1, 1), tree(1, None, 1)) == False
""", """
if not first or not second: return first is second
return first.val == second.val and same_tree(first.left, second.left) and same_tree(first.right, second.right)
""", uses="tree", wrong=["def flat(node): return [node.val] + flat(node.left) + flat(node.right) if node else []\nreturn flat(first) == flat(second)", "if not first or not second: return True\nreturn first.val == second.val and same_tree(first.left, second.left) and same_tree(first.right, second.right)"])

P("symmetric-tree", "is_symmetric(root)", """
Return True if the left half of the tree is the mirror image of the right half.
""", """
example: is_symmetric(tree(1, 2, 2, 3, 4, 4, 3)) == True
leaning_the_same_way: is_symmetric(tree(1, 2, 2, None, 3, None, 3)) == False
one_node: is_symmetric(tree(1)) == True
different_values: is_symmetric(tree(1, 2, 3)) == False
one_side_only: is_symmetric(tree(1, 2)) == False
copied_instead_of_mirrored: is_symmetric(tree(1, 2, 2, 3, 4, 3, 4)) == False
gaps_that_match: is_symmetric(tree(1, 2, 2, 3, None, None, 3)) == True
both_lean_left: is_symmetric(tree(1, 2, 2, 2, None, 2)) == False
""", """
def mirrored(a, b):
    if not a or not b: return a is b
    return a.val == b.val and mirrored(a.left, b.right) and mirrored(a.right, b.left)
return mirrored(root.left, root.right)
""", uses="tree", wrong=["now = [root]\nwhile now:\n    line = [n.val for n in now]\n    if line != line[::-1]: return False\n    now = [c for n in now for c in (n.left, n.right) if c]\nreturn True",
            "def same(a, b):\n    if not a or not b: return a is b\n    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)\nreturn same(root.left, root.right)"])

P("construct-binary-tree-from-inorder-and-postorder-traversal", "build_tree(inorder, postorder)", """
Rebuild a tree from two lists of its values, which are all different. The first lists everything on a node's left, then the node, then everything on its right. The second lists the left side, the right side, and then the node. Return the root.
""", """
example: level_order(build_tree([9, 3, 15, 20, 7], [9, 15, 7, 20, 3])) == [3, 9, 20, None, None, 15, 7]
one_node: level_order(build_tree([-1], [-1])) == [-1]
only_left: level_order(build_tree([3, 2, 1], [3, 2, 1])) == [1, 2, None, 3]
only_right: level_order(build_tree([1, 2, 3], [3, 2, 1])) == [1, None, 2, None, 3]
more_on_the_left: level_order(build_tree([4, 2, 5, 1, 3], [4, 5, 2, 3, 1])) == [1, 2, 3, 4, 5]
""", """
if not inorder: return None
root = TreeNode(postorder[-1]); i = inorder.index(root.val)
root.left = build_tree(inorder[:i], postorder[:i])
root.right = build_tree(inorder[i + 1:], postorder[i:-1])
return root
""", uses="tree", wrong=["if not inorder: return None\nroot = TreeNode(postorder[-1]); i = inorder.index(root.val)\nroot.right = build_tree(inorder[:i], postorder[:i])\nroot.left = build_tree(inorder[i + 1:], postorder[i:-1])\nreturn root"])

P("populating-next-right-pointers-in-each-node-ii", "connect(root)", """
Every node also has next, which is None at first. Make it lead to the node directly to its right on the same level, even if that one has another parent or there's a gap between them. For the last node of a level it stays None. Return the root.
""", """
example: levels(connect(build(1, 2, 3, 4, 5, None, 7))) == [[1], [2, 3], [4, 5, 7]]
one_node: levels(connect(build(1))) == [[1]]
gap_in_the_middle: levels(connect(build(1, 2, 3, 4, None, None, 5))) == [[1], [2, 3], [4, 5]]
only_right: levels(connect(build(1, None, 2, None, 3))) == [[1], [2], [3]]
big_gap: levels(connect(build(1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8))) == [[1], [2, 3], [4, 5, 6], [7, 8]]
empty_or_not:
  assert connect(None) is None
  assert levels(connect(build(1, 2))) == [[1], [2]]
far_apart_on_the_last_level: levels(connect(build(1, 2, 3, 4, 5, 6, 7, 8, None, None, None, None, None, None, 9))) == [[1], [2, 3], [4, 5, 6, 7], [8, 9]]
""", """
now = [root] if root else []
while now:
    for a, b in zip(now, now[1:]): a.next = b
    now = [c for n in now for c in (n.left, n.right) if c]
return root
""", before="""
class Node:
    def __init__(self, val, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
""", helpers="""
def build(*items):
    # Builds a tree level by level, from left to right. None leaves a gap.
    nodes = [None if item is None else Node(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0]


def levels(root):
    # What you find on every level by following next from its first node.
    found, row = [], [root]
    while row:
        line, node = [], row[0]
        while node:
            line.append(node.val)
            assert len(line) <= len(row), "next leads to too many nodes"
            node = node.next
        found.append(line)
        row = [child for node in row for child in (node.left, node.right) if child]
    return found
""", wrong=["if root:\n    if root.left: root.left.next = root.right\n    if root.right and root.next: root.right.next = root.next.left\n    connect(root.left); connect(root.right)\nreturn root"])

P("flatten-binary-tree-to-linked-list", "flatten(root)", """
Turn the tree into one long chain that only goes right, so that every left is None. The order is: a node, then everything that was on its left, then everything that was on its right. Change the nodes themselves, without returning anything.
""", """
example: after(tree(1, 2, 5, 3, 4, None, 6)) == [1, 2, 3, 4, 5, 6]
only_left: after(tree(1, 2, None, 3)) == [1, 2, 3]
three_nodes: after(tree(1, 2, 3)) == [1, 2, 3]
left_and_then_right: after(tree(1, 2, None, None, 3)) == [1, 2, 3]
left_goes_deep: after(tree(1, 2, 6, 3, 5, None, None, None, 4)) == [1, 2, 3, 4, 5, 6]
nothing_to_flatten:
  assert after(None) == []
  assert after(tree(1, 2)) == [1, 2]
""", """
node = root
while node:
    if node.left:
        end = node.left
        while end.right: end = end.right
        end.right, node.right, node.left = node.right, node.left, None
    node = node.right
""", uses="tree", helpers="""
def after(root):
    nodes, waiting = [], [root]
    while waiting:
        node = waiting.pop()
        if node:
            nodes.append(node)
            waiting += [node.right, node.left]
    before = [node.val for node in nodes]
    flatten(root)
    found, node = [], root
    while node:
        assert any(node is other for other in nodes), "part of the chain is a new node, not one of the tree's"
        assert node.left is None, f"node {node.val} still has something on its left"
        found.append(node.val)
        assert len(found) <= 100, "the chain goes round in a loop"
        node = node.right
    node = root
    for other in nodes if found == before else []:
        assert node is other, "the values are right, but they've moved to other nodes"
        node = node.right
    return found
""", wrong=["found, now = [], [root] if root else []\ndef go(node):\n    if node: found.append(node.val); go(node.left); go(node.right)\ngo(root)\nfor n in now: now += [c for c in (n.left, n.right) if c]\nfor a, b, value in zip(now, now[1:] + [None], found): a.left, a.right, a.val = None, b, value",
            "if root:\n    now = [root]\n    for n in now: now += [c for c in (n.left, n.right) if c]\n    for a, b in zip(now, now[1:] + [None]): a.left, a.right = None, b",
            "node = root\nwhile node:\n    if node.left:\n        node.left.right, node.right, node.left = node.right, node.left, None\n    node = node.right",
            "found = []\ndef go(node):\n    if node: found.append(node.val); go(node.left); go(node.right)\ngo(root)\nif root: root.left = root.right = None\nfor value in found[1:]: root.right = TreeNode(value); root = root.right"])

P("path-sum", "has_path(root, target)", """
Return True if there's a way from the root down to a leaf whose values add up to the target. A leaf is a node with nothing below it. An empty tree has no ways at all.
""", """
example: has_path(tree(5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1), 22) == True
no_such_path: has_path(tree(1, 2, 3), 5) == False
empty_tree: has_path(None, 0) == False
stops_before_a_leaf: has_path(tree(1, 2), 1) == False
negative_numbers: has_path(tree(-2, None, -3), -5) == True
goes_over_and_comes_back: has_path(tree(5, 9, None, -4), 10) == True
one_node: has_path(tree(1), 1) == True
right_child_only: has_path(tree(1, None, 2), 1) == False
""", """
if not root: return False
if not root.left and not root.right: return root.val == target
return has_path(root.left, target - root.val) or has_path(root.right, target - root.val)
""", uses="tree", wrong=["if not root: return target == 0\nreturn has_path(root.left, target - root.val) or has_path(root.right, target - root.val)",
            "if not root or root.val > target: return False\nif not root.left and not root.right: return root.val == target\nreturn has_path(root.left, target - root.val) or has_path(root.right, target - root.val)"])

P("sum-root-to-leaf-numbers", "sum_numbers(root)", """
Every node holds one digit. Each way from the root down to a leaf spells a number: 1, 2 and 3 on the way make 123. Return the sum of all these numbers.
""", """
example: sum_numbers(tree(1, 2, 3)) == 25
longer: sum_numbers(tree(4, 9, 0, 5, 1)) == 1026
one_node: sum_numbers(tree(7)) == 7
ends_with_zero: sum_numbers(tree(1, 0)) == 10
starts_with_zero: sum_numbers(tree(0, 1)) == 1
only_right: sum_numbers(tree(4, None, 9, None, 5)) == 495
""", """
def total(node, number):
    if not node: return 0
    number = number * 10 + node.val
    return total(node.left, number) + total(node.right, number) if node.left or node.right else number
return total(root, 0)
""", uses="tree", wrong=["def total(node, number):\n    if not node: return number\n    number = number * 10 + node.val\n    return total(node.left, number) + total(node.right, number)\nreturn total(root, 0)",
            "def total(node, number):\n    if not node: return number\n    number = number * 10 + node.val\n    return total(node.left, number) + total(node.right, number)\nreturn total(root, 0) // 2"])

P("binary-tree-maximum-path-sum", "best_path(root)", """
A path goes from node to node along the lines of the tree, and visits each node at most once. It can start and end anywhere, and needn't pass the root, but it has at least one node. Return the biggest sum of a path.
""", """
example: best_path(tree(-10, 9, 20, None, None, 15, 7)) == 42
all_nodes: best_path(tree(1, 2, 3)) == 6
one_negative_node: best_path(tree(-3)) == -3
all_negative: best_path(tree(-2, -1)) == -1
better_without_a_child: best_path(tree(2, -1)) == 2
long_way: best_path(tree(5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1)) == 48
through_a_negative_node: best_path(tree(-1, 5, 6)) == 10
only_one_child_helps: best_path(tree(1, 2, -5)) == 3
""", """
best = float("-inf")
def down(node):
    nonlocal best
    if not node: return 0
    a, b = max(0, down(node.left)), max(0, down(node.right))
    best = max(best, a + b + node.val)
    return node.val + max(a, b)
down(root)
return best
""", uses="tree", wrong=["best = 0\ndef down(node):\n    nonlocal best\n    if not node: return 0\n    a, b = max(0, down(node.left)), max(0, down(node.right))\n    best = max(best, a + b + node.val)\n    return node.val + max(a, b)\ndown(root)\nreturn best",
            "best = float('-inf')\ndef down(node):\n    nonlocal best\n    if not node: return 0\n    a, b = max(0, down(node.left)), max(0, down(node.right))\n    best = max(best, a + b + node.val)\n    return node.val + a + b\ndown(root)\nreturn best",
            "best = float('-inf')\ndef down(node):\n    nonlocal best\n    if not node: return 0\n    a, b = down(node.left), down(node.right)\n    best = max(best, a + b + node.val)\n    return node.val + max(a, b)\ndown(root)\nreturn best"])

P("binary-search-tree-iterator", "class InOrder", """
Go through a binary search tree from the smallest value to the biggest, one at a time. next returns the next value, and has_next returns True if there is one. next is only used when there is. Try it without putting all the values in a list first.
""", """
example:
  numbers = InOrder(tree(7, 3, 15, None, None, 9, 20))
  assert numbers.next() == 3
  assert numbers.next() == 7
  assert numbers.has_next() == True
  assert numbers.next() == 9
  assert numbers.has_next() == True
  assert numbers.next() == 15
  assert numbers.has_next() == True
  assert numbers.next() == 20
  assert numbers.has_next() == False
one_node: everything(InOrder(tree(5))) == [5]
only_left: everything(InOrder(tree(3, 2, None, 1))) == [1, 2, 3]
only_right: everything(InOrder(tree(1, None, 2, None, 3))) == [1, 2, 3]
asking_twice_moves_nothing:
  numbers = InOrder(tree(2, 1))
  assert numbers.has_next() == True
  assert numbers.has_next() == True
  assert numbers.next() == 1
turning_back: everything(InOrder(tree(6, 2, 8, 1, 4, None, None, None, None, 3, 5))) == [1, 2, 3, 4, 5, 6, 8]
with_a_zero: everything(InOrder(tree(0, -1, 1))) == [-1, 0, 1]
""", """
class InOrder:
    def __init__(self, root): self.stack = []; self.push(root)
    def push(self, node):
        while node: self.stack.append(node); node = node.left
    def next(self):
        node = self.stack.pop(); self.push(node.right)
        return node.val
    def has_next(self): return bool(self.stack)
""", starter="""
class InOrder:
    def __init__(self, root):
        pass

    def next(self):
        pass

    def has_next(self):
        pass
""", uses="tree", helpers="""
def everything(numbers):
    found = []
    while numbers.has_next():
        found.append(numbers.next())
        assert len(found) <= 100, "it never ends"
    return found
""", wrong=["class InOrder:\n    def __init__(self, root): self.stack = [root]\n    def next(self):\n        node = self.stack.pop(); self.stack += [c for c in (node.right, node.left) if c]\n        return node.val\n    def has_next(self): return bool(self.stack)"])

P("count-complete-tree-nodes", "count_nodes(root)", """
Every level of this tree is full, except perhaps the last one, which is filled from the left. Return the number of nodes. Can you do it without visiting every one?
""", """
example: count_nodes(tree(1, 2, 3, 4, 5, 6)) == 6
empty_tree: count_nodes(None) == 0
one_node: count_nodes(tree(1)) == 1
completely_full: count_nodes(tree(*range(7))) == 7
one_on_the_last_level: count_nodes(tree(*range(8))) == 8
two_nodes: count_nodes(tree(1, 2)) == 2
many_nodes: count_nodes(tree(*range(50_000))) == 50_000
""", """
def height(node, side):
    count = 0
    while node: count += 1; node = getattr(node, side)
    return count
left, right = height(root, "left"), height(root, "right")
return 2 ** left - 1 if left == right else 1 + count_nodes(root.left) + count_nodes(root.right)
""", uses="tree", wrong=["count = 0\nwhile root: count += 1; root = root.left\nreturn 2 ** count - 1"])

P("average-of-levels-in-binary-tree", "averages(root)", """
Return the average value of each level of the tree, from top to bottom.
""", """
example: rounded(averages(tree(3, 9, 20, None, None, 15, 7))) == [3, 14.5, 11]
lower_level_on_the_left: rounded(averages(tree(3, 9, 20, 15, 7))) == [3, 14.5, 11]
one_node: rounded(averages(tree(5))) == [5]
negative_numbers: rounded(averages(tree(0, -1, -2))) == [0, -1.5]
one_per_level: rounded(averages(tree(1, 2, None, 3))) == [1, 2, 3]
three_on_a_level: rounded(averages(tree(1, 2, 3, 4, 5, None, 9))) == [1, 2.5, 6]
with_a_zero: rounded(averages(tree(1, 0, 4))) == [1, 2]
four_on_a_level: rounded(averages(tree(0, 1, 2, 3, 3, 3, 4))) == [0, 1.5, 3.25]
""", """
answer, now = [], [root]
while now:
    answer.append(sum(n.val for n in now) / len(now))
    now = [c for n in now for c in (n.left, n.right) if c]
return answer
""", uses="tree", helpers="""
def rounded(answer):
    # Tiny differences from rounding are fine.
    return [round(number, 5) for number in answer]
""", wrong=["answer, now = [], [root]\nwhile now:\n    answer.append(sum(n.val for n in now) // len(now))\n    now = [c for n in now for c in (n.left, n.right) if c]\nreturn answer"])

P("binary-tree-zigzag-level-order-traversal", "zigzag_levels(root)", """
Return the values of each level as a list, from top to bottom. The first level goes from left to right, the next from right to left, and so on, switching every time. An empty tree gives an empty list.
""", """
example: zigzag_levels(tree(3, 9, 20, None, None, 15, 7)) == [[3], [20, 9], [15, 7]]
one_node: zigzag_levels(tree(1)) == [[1]]
empty_tree: zigzag_levels(None) == []
with_a_gap: zigzag_levels(tree(1, 2, 3, 4, None, None, 5)) == [[1], [3, 2], [4, 5]]
four_levels: zigzag_levels(tree(*range(1, 16))) == [[1], [3, 2], [4, 5, 6, 7], [15, 14, 13, 12, 11, 10, 9, 8]]
only_left: zigzag_levels(tree(1, 2, None, 3)) == [[1], [2], [3]]
""", """
answer, now = [], [root] if root else []
while now:
    line = [n.val for n in now]
    answer.append(line[::-1] if len(answer) % 2 else line)
    now = [c for n in now for c in (n.left, n.right) if c]
return answer
""", uses="tree", wrong=["answer, now = [], [root] if root else []\nwhile now:\n    answer.append([n.val for n in now])\n    now = [c for n in now for c in (n.left, n.right) if c]\nreturn answer",
            "answer, now = [], [root] if root else []\nwhile now:\n    answer.append([n.val for n in now])\n    now = [c for n in now for c in (n.right, n.left) if c]\nreturn answer"])

P("minimum-absolute-difference-in-bst", "smallest_gap(root)", """
In a binary search tree, everything on a node's left is smaller and everything on its right is bigger. Return the smallest difference between any two values. There are at least two nodes.
""", """
example: smallest_gap(tree(4, 2, 6, 1, 3)) == 1
between_neighbours: smallest_gap(tree(1, 0, 48, None, None, 12, 49)) == 1
not_directly_connected: smallest_gap(tree(236, 104, 701, None, 227, None, 911)) == 9
two_nodes: smallest_gap(tree(5, 1)) == 4
a_bend: smallest_gap(tree(1, None, 5, 3)) == 2
far_from_the_root: smallest_gap(tree(50, 20, 90, 10, 48, 60, 99)) == 2
with_a_zero: smallest_gap(tree(2, 0, 9)) == 2
right_and_then_left: smallest_gap(tree(10, None, 20, 11)) == 1
""", """
def ordered(node): return ordered(node.left) + [node.val] + ordered(node.right) if node else []
found = ordered(root)
return min(b - a for a, b in zip(found, found[1:]))
""", uses="tree", wrong=["def gaps(node): return [abs(node.val - c.val) for c in (node.left, node.right) if c] + gaps(node.left) + gaps(node.right) if node else []\nreturn min(gaps(root))"])

P("surrounded-regions", "capture(board)", """
The board is a grid of "X" and "O". Cells with O that touch at a side, not just at a corner, form an area. Change every area to X, unless one of its cells is on the edge of the board. Change the board itself, without returning anything.
""", """
example: after("XXXX", "XOOX", "XXOX", "XOXX") == ["XXXX", "XXXX", "XXXX", "XOXX"]
one_in_the_middle: after("XXX", "XOX", "XXX") == ["XXX", "XXX", "XXX"]
several_areas: after("XXXXX", "XOXOX", "XXXOX", "XOXXX") == ["XXXXX", "XXXXX", "XXXXX", "XOXXX"]
corners_dont_connect: after("OXX", "XOX", "XXX") == ["OXX", "XXX", "XXX"]
connected_to_the_edge: after("XOXXX", "XOOXX", "XXXOX", "XXXXX") == ["XOXXX", "XOOXX", "XXXXX", "XXXXX"]
winding_way_out:
  assert after("XXXXX", "XOOOX", "XXXOX", "XOXOX") == ["XXXXX", "XOOOX", "XXXOX", "XOXOX"]
  assert after("XXXXX", "XOOOX", "XXXOX", "XXXXX") == ["XXXXX"] * 4
open_at_the_side:
  assert after("XXXXX", "OOXOO", "XXXXX") == ["XXXXX", "OOXOO", "XXXXX"]
  assert after("XXXXX", "OOXOX", "XXXXX") == ["XXXXX", "OOXXX", "XXXXX"]
""", """
height, width = len(board), len(board[0])
waiting = [(r, c) for r in range(height) for c in range(width) if (r in (0, height - 1) or c in (0, width - 1)) and board[r][c] == "O"]
safe = set(waiting)
for r, c in waiting:
    for i, j in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= i < height and 0 <= j < width and board[i][j] == "O" and (i, j) not in safe: safe.add((i, j)); waiting.append((i, j))
for r in range(height):
    for c in range(width):
        if (r, c) not in safe: board[r][c] = "X"
""", helpers="""
def after(*lines):
    board = [list(line) for line in lines]
    capture(board)
    return ["".join(row) for row in board]
""", wrong=["for r in range(1, len(board) - 1):\n    for c in range(1, len(board[0]) - 1): board[r][c] = 'X'"])

P("evaluate-division", "divide(equations, results, questions)", """
Each equation ["a", "b"] with its result 2.0 means that a / b = 2. Answer each question ["c", "d"] with the value of c / d, which can follow from several equations. The answer is -1 if it can't be worked out, or if a letter isn't in any equation.
a / b = 2 and b / c = 3 -> a / c is 6, and b / a is 0.5
""", """
example: rounded(divide([["a", "b"], ["b", "c"]], [2.0, 3.0], [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]])) == [6, 0.5, -1, 1, -1]
other_way_round: rounded(divide([["a", "b"]], [4.0], [["b", "a"], ["a", "b"]])) == [0.25, 4]
nothing_in_common: rounded(divide([["a", "b"], ["c", "d"]], [2.0, 5.0], [["a", "d"], ["c", "d"]])) == [-1, 5]
through_a_shared_one: rounded(divide([["a", "c"], ["b", "c"]], [6.0, 2.0], [["a", "b"]])) == [3]
long_way: rounded(divide([["a", "b"], ["b", "c"], ["c", "d"], ["d", "e"]], [2.0, 2.0, 2.0, 2.0], [["a", "e"], ["e", "a"], ["d", "b"]])) == [16, 0.0625, 0.25]
longer_names: rounded(divide([["ab", "bc"]], [1.5], [["ab", "bc"], ["a", "b"]])) == [1.5, -1]
in_a_circle: rounded(divide([["a", "b"], ["b", "c"], ["a", "c"], ["d", "e"]], [2.0, 3.0, 6.0, 5.0], [["a", "d"]])) == [-1]
joined_later: rounded(divide([["a", "b"], ["c", "d"], ["a", "c"]], [2.0, 5.0, 3.0], [["b", "d"]])) == [7.5]
""", """
near = {}
for (a, b), value in zip(equations, results): near.setdefault(a, {})[b] = value; near.setdefault(b, {})[a] = 1 / value
def answer(a, b):
    if a not in near or b not in near: return -1.0
    found, waiting = {a: 1.0}, [a]
    for x in waiting:
        for y, value in near[x].items():
            if y not in found: found[y] = found[x] * value; waiting.append(y)
    return found.get(b, -1.0)
return [answer(a, b) for a, b in questions]
""", helpers="""
def rounded(answer):
    # Tiny differences from rounding are fine.
    return [round(number, 5) for number in answer]
""", wrong=["near = {}\nfor (a, b), value in zip(equations, results): near.setdefault(a, {})[b] = value; near.setdefault(b, {})[a] = 1 / value\ndef answer(a, b):\n    if a == b: return 1.0\n    found, waiting = {a: 1.0}, [a]\n    for x in waiting:\n        for y, value in near.get(x, {}).items():\n            if y not in found: found[y] = found[x] * value; waiting.append(y)\n    return found.get(b, -1.0)\nreturn [answer(a, b) for a, b in questions]",
            "near = {}\nfor (a, b), value in zip(equations, results): near.setdefault(a, {})[b] = value; near.setdefault(b, {})[a] = 1 / value\nreturn [1.0 if a == b and a in near else near.get(a, {}).get(b, -1.0) for a, b in questions]"])

P("course-schedule-ii", "course_order(count, needs)", """
Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b before you can take a. Return an order in which you can take them all. Any order that works is fine. Return an empty list if there isn't one.
2 courses with [[1, 0]] -> [0, 1]
""", """
example: check(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
two_courses: check(2, [[1, 0]])
no_rules: check(3, [])
in_a_row_backwards: check(4, [[0, 1], [1, 2], [2, 3]])
mixed: check(4, [[0, 3], [3, 1], [3, 2], [1, 2]])
in_a_circle: course_order(2, [[1, 0], [0, 1]]) == []
partly_in_a_circle: course_order(3, [[0, 1], [1, 0]]) == []
a_circle_of_three: course_order(3, [[0, 1], [1, 2], [2, 0]]) == []
""", """
left, opens = [0] * count, [[] for _ in range(count)]
for a, b in needs: left[a] += 1; opens[b].append(a)
order = [c for c in range(count) if not left[c]]
for c in order:
    for a in opens[c]:
        left[a] -= 1
        if not left[a]: order.append(a)
return order if len(order) == count else []
""", helpers="""
def check(count, needs):
    order = course_order(count, [list(pair) for pair in needs])
    assert sorted(order) == list(range(count)), f"{order} doesn't have every course once"
    for a, b in needs:
        assert order.index(b) < order.index(a), f"{b} has to come before {a} in {order}"
""", wrong=["return sorted(range(count), key=lambda c: sum(a == c for a, b in needs))",
            "left, opens = [0] * count, [[] for _ in range(count)]\nfor a, b in needs: left[a] += 1; opens[b].append(a)\norder = [c for c in range(count) if not left[c]]\nfor c in order:\n    for a in opens[c]:\n        left[a] -= 1\n        if not left[a]: order.append(a)\nreturn order"])

P("snakes-and-ladders", "fewest_rolls(board)", """
The squares of the board are numbered from 1, starting at the bottom left. The bottom row goes right, the next one left, and so on, switching every time. You start on 1, and each roll of a die moves you 1 to 6 squares on, but never past the last one.
If the square you land on isn't -1, you must go to the square that it names, up a ladder or down a snake. If that one has a ladder or snake too, it doesn't count until you land there with a roll. Return the fewest rolls that get you to the last square, or -1 if you can't get there.
""", """
example: fewest_rolls([[-1, -1, -1, -1, -1, -1], [-1, -1, -1, -1, -1, -1], [-1, -1, -1, -1, -1, -1], [-1, 35, -1, -1, 13, -1], [-1, -1, -1, -1, -1, -1], [-1, 15, -1, -1, -1, -1]]) == 4
small_board: fewest_rolls([[-1, -1], [-1, 3]]) == 1
no_snakes_or_ladders: fewest_rolls([[-1] * 5 for _ in range(5)]) == 4
ladder_to_the_end: fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1], [-1, 16, -1, -1]]) == 1
always_back_to_the_start: fewest_rolls([[1, -1, -1], [1, 1, 1], [-1, 1, 1]]) == -1
one_ladder_per_roll: fewest_rolls([[-1, -1, -1, -1], [16, -1, -1, -1], [-1, -1, -1, -1], [-1, 9, -1, -1]]) == 2
second_row_goes_left: fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, 16], [-1, -1, -1, -1]]) == 1
odd_number_of_rows: fewest_rolls([[-1, -1, -1], [-1, -1, -1], [-1, -1, 9]]) == 1
down_a_snake_is_quickest: fewest_rolls([[-1] * 7, [-1] * 7, [17] + [-1] * 6, [-1] * 6 + [49], [-1] * 7, [-1] * 7, [-1, 25, -1, -1, -1, -1, -1]]) == 3
""", """
size = len(board); goal = size * size
def leads_to(square):
    row, column = divmod(square - 1, size)
    if row % 2: column = size - 1 - column
    there = board[size - 1 - row][column]
    return square if there == -1 else there
rolls, waiting = {1: 0}, [1]
for square in waiting:
    if square == goal: return rolls[square]
    for i in range(square + 1, min(square + 6, goal) + 1):
        there = leads_to(i)
        if there not in rolls: rolls[there] = rolls[square] + 1; waiting.append(there)
return -1
""", wrong=["""
size = len(board); goal = size * size
def leads_to(square):
    while True:
        row, column = divmod(square - 1, size)
        if row % 2: column = size - 1 - column
        there = board[size - 1 - row][column]
        if there in (-1, square) or there == 1: return square if there == -1 else there
        square = there
rolls, waiting = {1: 0}, [1]
for square in waiting:
    if square == goal: return rolls[square]
    for i in range(square + 1, min(square + 6, goal) + 1):
        there = leads_to(i)
        if there not in rolls: rolls[there] = rolls[square] + 1; waiting.append(there)
return -1
""", """
size = len(board); goal = size * size
def leads_to(square):
    row, column = divmod(square - 1, size)
    there = board[size - 1 - row][column]
    return square if there == -1 else there
rolls, waiting = {1: 0}, [1]
for square in waiting:
    if square == goal: return rolls[square]
    for i in range(square + 1, min(square + 6, goal) + 1):
        there = leads_to(i)
        if there not in rolls: rolls[there] = rolls[square] + 1; waiting.append(there)
return -1
"""])

P("minimum-genetic-mutation", "fewest_changes(start, end, bank)", """
A gene is eight letters, each A, C, G or T. One change replaces one letter, and the result must be in the bank. Return the fewest changes that turn start into end, or -1 if there's no way. The start needn't be in the bank.
""", """
example: fewest_changes("AACCGGTT", "AAACGGTA", ["AACCGGTA", "AACCGCTA", "AAACGGTA"]) == 2
one_change: fewest_changes("AACCGGTT", "AACCGGTA", ["AACCGGTA"]) == 1
end_not_in_the_bank: fewest_changes("AACCGGTT", "AACCGGTA", []) == -1
missing_step: fewest_changes("AAAAACCC", "AACCCCCC", ["AACCCCCC"]) == -1
three_changes: fewest_changes("AAAAACCC", "AACCCCCC", ["AAAACCCC", "AAACCCCC", "AACCCCCC"]) == 3
the_long_way_round: fewest_changes("AAAAAAAA", "CCAAAAAA", ["GAAAAAAA", "GCAAAAAA", "CCAAAAAA"]) == 3
two_ways: fewest_changes("AAAAAAAA", "CCAAAAAA", ["GAAAAAAA", "GCAAAAAA", "CAAAAAAA", "CCAAAAAA"]) == 2
""", """
steps, waiting = {start: 0}, [start]
for gene in waiting:
    if gene == end: return steps[gene]
    for other in bank:
        if other not in steps and sum(a != b for a, b in zip(gene, other)) == 1: steps[other] = steps[gene] + 1; waiting.append(other)
return -1
""", wrong=["return sum(a != b for a, b in zip(start, end)) if end in bank else -1"])

P("design-add-and-search-words-data-structure", "class WordBook", """
Build a book of words. add puts in a word. search returns True if a word in the book fits completely, where a dot stands for any one letter. Searching must be quick, however many words there are.
After adding "bad" -> "b.d" and "..." fit, but "ba" and "bad." don't
""", """
example:
  book = WordBook()
  for word in ("bad", "dad", "mad"):
      book.add(word)
  assert book.search("pad") == False
  assert book.search("bad") == True
  assert book.search(".ad") == True
  assert book.search("b..") == True
empty_book:
  book = WordBook()
  assert book.search("a") == False
  assert book.search(".") == False
only_whole_words:
  book = WordBook()
  book.add("apple")
  assert book.search("app") == False
  assert book.search("....") == False
  assert book.search("apple.") == False
  assert book.search(".....") == True
dot_in_the_middle:
  book = WordBook()
  book.add("cat")
  book.add("cot")
  assert book.search("c.t") == True
  assert book.search("c.p") == False
  assert book.search(".o.") == True
trying_other_ways:
  book = WordBook()
  book.add("ab")
  book.add("cd")
  assert book.search(".d") == True
  assert book.search("a.") == True
  assert book.search("ad") == False
a_word_inside_another:
  book = WordBook()
  book.add("a")
  book.add("ab")
  assert book.search("a") == True
  assert book.search("..") == True
  assert book.search("...") == False
many_words:
  book = WordBook()
  words = ["".join(chr(97 + int(digit)) for digit in str(number)) for number in range(10_000, 30_000)]
  for word in words[:10_000]:
      book.add(word)
  for word in words[10_000:]:
      assert book.search(word) == False
      assert book.search(word[:4] + ".") == False
asking_two_books_the_same:
  book = WordBook()
  other = WordBook()
  book.add("zoo")
  assert book.search("z..") == True
  assert other.search("z..") == False
""", """
class WordBook:
    def __init__(self): self.root = {}
    def add(self, word):
        node = self.root
        for c in word: node = node.setdefault(c, {})
        node["end"] = True
    def search(self, pattern):
        nodes = [self.root]
        for p in pattern: nodes = [n for node in nodes for c, n in node.items() if c != "end" and p in (c, ".")]
        return any("end" in node for node in nodes)
""", slow="""
class WordBook:
    def __init__(self): self.words = []
    def add(self, word): self.words.append(word)
    def search(self, pattern): return any(len(w) == len(pattern) and all(p in (c, ".") for c, p in zip(w, pattern)) for w in self.words)
""", starter="""
class WordBook:
    def __init__(self):
        pass

    def add(self, word):
        pass

    def search(self, pattern):
        pass
""", wrong=["class WordBook:\n    def __init__(self): self.root = {}\n    def add(self, word):\n        node = self.root\n        for c in word: node = node.setdefault(c, {})\n    def search(self, pattern):\n        nodes = [self.root]\n        for p in pattern: nodes = [n for node in nodes for c, n in node.items() if p in (c, '.')]\n        return bool(nodes)"])

P("word-search-ii", "find_words(board, words)", """
The board is a list of texts, one per row. Return the words that you can spell by going from letter to letter, up, down, left or right, without using a cell twice in the same word. Each word is returned once, in any order. Can you look for all the words at the same time?
""", """
example: sorted(find_words(["oaan", "etae", "ihkr", "iflv"], ["oath", "pea", "eat", "rain"])) == ["eat", "oath"]
same_cell_twice: sorted(find_words(["ab", "cd"], ["aba", "abdb"])) == []
one_cell: sorted(find_words(["a"], ["a", "aa"])) == ["a"]
one_inside_another: sorted(find_words(["abc"], ["abc", "a", "ab", "ac"])) == ["a", "ab", "abc"]
backwards: sorted(find_words(["abc"], ["cba"])) == ["cba"]
not_diagonally: sorted(find_words(["ab", "cd"], ["ad", "bd"])) == ["bd"]
found_in_two_places: sorted(find_words(["aba"], ["ab"])) == ["ab"]
back_after_a_dead_end: sorted(find_words(["cac", "bcc"], ["acccb"])) == ["acccb"]
""", """
root = {}
for word in words:
    node = root
    for c in word: node = node.setdefault(c, {})
    node["word"] = word
found, used = set(), set()
def go(r, c, node):
    if not (0 <= r < len(board) and 0 <= c < len(board[0])) or (r, c) in used or board[r][c] not in node: return
    node = node[board[r][c]]
    if "word" in node: found.add(node["word"])
    used.add((r, c))
    for i, j in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)): go(i, j, node)
    used.discard((r, c))
for r in range(len(board)):
    for c in range(len(board[0])): go(r, c, root)
return list(found)
""", wrong=["def go(r, c, word):\n    if not word: return True\n    if not (0 <= r < len(board) and 0 <= c < len(board[0])) or board[r][c] != word[0]: return False\n    return any(go(i, j, word[1:]) for i, j in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)))\nreturn [w for w in words if any(go(r, c, w) for r in range(len(board)) for c in range(len(board[0])))]"])
