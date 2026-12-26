# Clone Graph
#
# Every node has a value and a list of neighbours, and you can get from any node to
# all the others. Copy the whole graph. The copy must consist of new nodes only.
# Return the copy of the node you're given, or None if there isn't one. The values are
# all different.
#
# https://leetcode.com/problems/clone-graph
# Press Cmd+B to run the tests.


class Node:
    def __init__(self, val, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []


def clone(node):
    if not node: return None
    copies, waiting = {node: Node(node.val)}, [node]
    for old in waiting:
        for other in old.neighbors:
            if other not in copies: copies[other] = Node(other.val); waiting.append(other)
            copies[old].neighbors.append(copies[other])
    return copies[node]


# ---- Tests ----


def check_copy(links):
    # links[0] lists the positions of the first node's neighbours, and so on.
    nodes = [Node(i + 1) for i in range(len(links))]
    for node, others in zip(nodes, links):
        node.neighbors = [nodes[other] for other in others]
    copy = clone(nodes[0])
    assert copy is not None, "clone didn't return anything"
    assert copy.val == 1, f"clone returned the copy of node {copy.val}, not of the node it got"
    seen, waiting = {copy.val: copy}, [copy]
    for node in waiting:
        assert node not in nodes, f"node {node.val} is an original, not a copy"
        for other in node.neighbors:
            assert seen.get(other.val, other) is other, f"node {other.val} was copied twice"
            if other.val not in seen:
                seen[other.val] = other
                waiting.append(other)
    found = [sorted(other.val - 1 for other in seen[i + 1].neighbors) if i + 1 in seen else None for i in range(len(links))]
    assert found == [sorted(others) for others in links]
    assert [[nodes.index(other) for other in node.neighbors] for node in nodes] == links, "the original was changed"


def test_example():
    check_copy([[1, 3], [0, 2], [1, 3], [0, 2]])


def test_one_node():
    check_copy([[]])


def test_two_nodes():
    check_copy([[1], [0]])


def test_everyone_connected():
    check_copy([[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]])


def test_in_a_row():
    check_copy([[1], [0, 2], [1, 3], [2]])


def test_empty_or_not():
    check_copy([[]])
    assert clone(None) is None
