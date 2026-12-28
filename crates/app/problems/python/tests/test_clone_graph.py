# Tests for clone_graph.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from clone_graph import Node, clone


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
    waiting = [clone(nodes[0])]
    for node in waiting:
        assert node not in seen.values(), "a second copy of the same graph has nodes of the first one"
        waiting.extend(other for other in node.neighbors if other not in waiting)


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


def test_random_1():
    check_copy([[1, 3], [0, 2], [1, 5], [0, 4, 5], [3], [2, 3]])


def test_random_2():
    check_copy([[1, 3], [0, 2], [1], [0]])


def test_random_3():
    check_copy([[1, 2, 3], [0, 3], [0], [0, 1]])


def test_random_4():
    check_copy([[1, 2], [0], [0]])


def test_random_5():
    check_copy([[1, 2], [0, 2], [0, 1]])


def test_random_6():
    check_copy([[1, 3, 5], [0, 2], [1, 4], [0], [2], [0]])


def test_random_7():
    check_copy([[1, 2, 3], [0, 3, 4], [0], [0, 1], [1]])


def test_random_8():
    check_copy([[1], [0, 2, 3, 4, 5], [1], [1], [1], [1]])


def test_random_9():
    check_copy([[1, 2], [0], [0, 3], [2]])


def test_random_10():
    check_copy([[1, 2, 3], [0], [0], [0]])


def test_random_11():
    check_copy([[1, 2, 3], [0, 3], [0, 3], [0, 1, 2]])


def test_random_12():
    check_copy([[1, 2], [0, 3], [0, 4], [1], [2]])


def test_random_13():
    check_copy([[1, 3, 4], [0, 2], [1, 5], [0, 4], [0, 3], [2]])


def test_random_14():
    check_copy([[1, 4], [0, 2, 3], [1, 4], [1], [0, 2]])


def test_random_15():
    check_copy([[1, 2, 3, 4], [0], [0, 5], [0], [0, 5], [2, 4]])


def test_every_call_starts_fresh():
    tests = [test_example, test_one_node, test_two_nodes, test_everyone_connected, test_in_a_row,
             test_empty_or_not, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
