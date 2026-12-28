# Tests for flatten_binary_tree_to_linked_list.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from flatten_binary_tree_to_linked_list import TreeNode, flatten


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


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


def test_example():
    assert after(tree(1, 2, 5, 3, 4, None, 6)) == [1, 2, 3, 4, 5, 6]


def test_only_left():
    assert after(tree(1, 2, None, 3)) == [1, 2, 3]


def test_three_nodes():
    assert after(tree(1, 2, 3)) == [1, 2, 3]


def test_left_and_then_right():
    assert after(tree(1, 2, None, None, 3)) == [1, 2, 3]


def test_left_goes_deep():
    assert after(tree(1, 2, 6, 3, 5, None, None, None, 4)) == [1, 2, 3, 4, 5, 6]


def test_nothing_to_flatten():
    assert after(None) == []
    assert after(tree(1, 2)) == [1, 2]


def test_two_nodes():
    assert after(tree(1, 2)) == [1, 2]


def test_completely_full():
    assert after(tree(1, 2, 5, 3, 4, 6, 7)) == [1, 2, 3, 4, 5, 6, 7]


def test_left_only_further_down():
    assert after(tree(1, None, 2, 3)) == [1, 2, 3]


def test_left_of_the_right_side():
    assert after(tree(1, 2, 3, None, None, 4, 5)) == [1, 2, 3, 4, 5]


def test_equal_values():
    assert after(tree(1, 1, 2, 1)) == [1, 1, 1, 2]


def test_random_1():
    assert after(tree(5, 11, 13, 12, 0, None, 20, 12, None, None, None, None, 14)) == [5, 11, 12, 12, 0, 13, 20, 14]


def test_random_2():
    assert after(tree(4, 1, None, 10, 10, None, None, None, 2, 2)) == [4, 1, 10, 10, 2, 2]


def test_random_3():
    assert after(tree(9, 3, None, None, 2)) == [9, 3, 2]


def test_random_4():
    assert after(tree(18, 8, 15, None, 2)) == [18, 8, 2, 15]


def test_random_5():
    assert after(tree(0, 9, None, None, 3, 17)) == [0, 9, 3, 17]


def test_random_6():
    assert after(tree(15, 1, 2, None, 8, None, 16)) == [15, 1, 8, 2, 16]


def test_random_7():
    assert after(tree(13, 9, 12, 18, 10)) == [13, 9, 18, 10, 12]


def test_random_8():
    assert after(tree(20, 9, None, None, 8, 14)) == [20, 9, 8, 14]


def test_random_9():
    assert after(tree(6, 17, 16, 14, 5, None, None, 3, 16, None, 1, None, None, None, None, 18)) == [6, 17, 14, 3, 16, 5, 1, 18, 16]


def test_random_10():
    assert after(tree(15, 6, 4, None, None, None, 5, 8, 18, None, 6)) == [15, 6, 4, 5, 8, 6, 18]


def test_random_11():
    assert after(tree(8, 9, None, None, 18)) == [8, 9, 18]


def test_random_12():
    assert after(tree(10, 16, 1, None, None, 12, None, None, 10)) == [10, 16, 1, 12, 10]


def test_random_13():
    assert after(tree(11, 8)) == [11, 8]


def test_random_14():
    assert after(tree(20, None, 4, 7, None, 2, None, 16, None, None, 5, None, 2)) == [20, 4, 7, 2, 16, 5, 2]


def test_random_15():
    assert after(tree(5, 15, 15, 4, 3)) == [5, 15, 4, 3, 15]


def test_random_16():
    assert after(tree(1, 9, 3, None, None, 8)) == [1, 9, 3, 8]


def test_random_17():
    assert after(tree(19, 18, 5, 7)) == [19, 18, 7, 5]


def test_random_18():
    assert after(tree(3, 13, None, 14, 6)) == [3, 13, 14, 6]


def test_random_19():
    assert after(tree(12, 7, 5, 19, 8, 13)) == [12, 7, 19, 8, 5, 13]


def test_random_20():
    assert after(tree(12, None, 20, 0, None, 14, 9, None, 3)) == [12, 20, 0, 14, 3, 9]


def test_random_21():
    assert after(tree(18, 12, None, 12)) == [18, 12, 12]


def test_random_22():
    assert after(tree(1, None, 0, 12, None, 15, 7)) == [1, 0, 12, 15, 7]


def test_random_23():
    assert after(tree(9, 6, 12, None, 14, None, None, 14, None, 0, None, 17)) == [9, 6, 14, 14, 0, 17, 12]


def test_random_24():
    assert after(tree(10, None, 2, 16, 6, 5, None, None, None, None, 17)) == [10, 2, 16, 5, 17, 6]


def test_random_25():
    assert after(tree(12, 18, 8, None, None, 9, 7, None, None, 17, None, 14)) == [12, 18, 8, 9, 7, 17, 14]


def test_every_call_starts_fresh():
    tests = [test_example, test_only_left, test_three_nodes, test_left_and_then_right,
             test_left_goes_deep, test_nothing_to_flatten, test_two_nodes, test_completely_full,
             test_left_only_further_down, test_left_of_the_right_side, test_equal_values, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
