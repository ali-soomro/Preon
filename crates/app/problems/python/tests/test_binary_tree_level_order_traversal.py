# Tests for binary_tree_level_order_traversal.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from binary_tree_level_order_traversal import TreeNode, levels


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(levels(tree(3, 9, 20, None, None, 15, 7))) == [[3], [9, 20], [15, 7]]


def test_one_node():
    assert plain(levels(tree(1))) == [[1]]


def test_empty():
    assert plain(levels(None)) == []


def test_one_side():
    assert plain(levels(tree(1, 2, None, 3))) == [[1], [2], [3]]


def test_gaps():
    assert plain(levels(tree(1, 2, 3, None, 4, None, 5))) == [[1], [2, 3], [4, 5]]


def test_equal_values_and_zero():
    assert plain(levels(tree(5, 0, 5, None, 5))) == [[5], [0, 5], [5]]


def test_only_right():
    assert plain(levels(tree(1, None, 2, None, 3))) == [[1], [2], [3]]


def test_full():
    assert plain(levels(tree(1, 2, 3, 4, 5, 6, 7))) == [[1], [2, 3], [4, 5, 6, 7]]


def test_negative_numbers():
    assert plain(levels(tree(-1, -2, -3))) == [[-1], [-2, -3]]


def test_random_1():
    assert plain(levels(tree(-8, -7, 9, 4, None, 1, 1))) == [[-8], [-7, 9], [4, 1, 1]]


def test_random_2():
    assert plain(levels(tree(7, -1, 1, 4, None, 5, None, None, 8, 3))) == [[7], [-1, 1], [4, 5], [8, 3]]


def test_random_3():
    assert plain(levels(tree(6, -2, 3, 7, 1, None, 6, None, None, None, None, 8, None, None, 9))) == [[6], [-2, 3], [7, 1, 6], [8], [9]]


def test_random_4():
    assert plain(levels(tree(3, 2, -3, None, None, None, 7))) == [[3], [2, -3], [7]]


def test_random_5():
    assert plain(levels(tree(2, 6, None, -5, 6, None, None, 8, -8, None, None, -9))) == [[2], [6], [-5, 6], [8, -8], [-9]]


def test_random_6():
    assert plain(levels(tree(-6, 1, 7, -2, 0, None, None, None, None, None, 5))) == [[-6], [1, 7], [-2, 0], [5]]


def test_random_7():
    assert plain(levels(tree(7, 3, -9, None, 1))) == [[7], [3, -9], [1]]


def test_random_8():
    assert plain(levels(tree(-5, -3))) == [[-5], [-3]]


def test_random_9():
    assert plain(levels(tree(0, None, -7, -9, None, -7))) == [[0], [-7], [-9], [-7]]


def test_random_10():
    assert plain(levels(tree(-4, -6, 9, 1, None, None, -2, 7, None, None, None, 5, None, -7))) == [[-4], [-6, 9], [1, -2], [7], [5], [-7]]


def test_random_11():
    assert plain(levels(tree(3, -8, -5, 0, -8, -7, -1, None, None, None, None, None, None, 1, None, None, -9))) == [[3], [-8, -5], [0, -8, -7, -1], [1], [-9]]


def test_random_12():
    assert plain(levels(tree(-2, None, -7, 9, 4, 0, None, None, None, None, 5, None, 0))) == [[-2], [-7], [9, 4], [0], [5], [0]]


def test_random_13():
    assert plain(levels(tree(1, -2, None, 9, -8, None, None, 9))) == [[1], [-2], [9, -8], [9]]


def test_random_14():
    assert plain(levels(tree(-1, 6, None, -2))) == [[-1], [6], [-2]]


def test_random_15():
    assert plain(levels(tree(-5, -9, -1, 9))) == [[-5], [-9, -1], [9]]


def test_random_16():
    assert plain(levels(tree(-8, 4, -1, 4, None, -6, 9, None, None, None, None, 6, None, None, 8, None, -3))) == [[-8], [4, -1], [4, -6, 9], [6], [8], [-3]]


def test_random_17():
    assert plain(levels(tree(-7, 1, -9, None, None, -7, 3, 2, -5, None, None, None, 2, 9))) == [[-7], [1, -9], [-7, 3], [2, -5], [2, 9]]


def test_random_18():
    assert plain(levels(tree(-1, None, -7, 0))) == [[-1], [-7], [0]]


def test_random_19():
    assert plain(levels(tree(-4, 7, None, None, -1, 5, None, -7, 9, -6, None, None, None, None, -3))) == [[-4], [7], [-1], [5], [-7, 9], [-6], [-3]]


def test_random_20():
    assert plain(levels(tree(-6, 9, -3, -6, None, 0, 3, None, None, None, None, 5, None, None, -2))) == [[-6], [9, -3], [-6, 0, 3], [5], [-2]]


def test_random_21():
    assert plain(levels(tree(7, 5, -6, None, None, -1, 3, None, -9, 2))) == [[7], [5, -6], [-1, 3], [-9, 2]]


def test_random_22():
    assert plain(levels(tree(-6, -3, 7, None, None, 5, None, None, 9, -1))) == [[-6], [-3, 7], [5], [9], [-1]]


def test_random_23():
    assert plain(levels(tree(7, None, 4, 0, 7, None, -3))) == [[7], [4], [0, 7], [-3]]


def test_random_24():
    assert plain(levels(tree(2, -5, 9, -5, 6, None, None, -9, -5))) == [[2], [-5, 9], [-5, 6], [-9, -5]]


def test_random_25():
    assert plain(levels(tree(-6, None, -5, 3, -7, 5, None, None, -7, -6, None, None, 2))) == [[-6], [-5], [3, -7], [5, -7], [-6, 2]]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_node, test_empty, test_one_side, test_gaps,
             test_equal_values_and_zero, test_only_right, test_full, test_negative_numbers,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
