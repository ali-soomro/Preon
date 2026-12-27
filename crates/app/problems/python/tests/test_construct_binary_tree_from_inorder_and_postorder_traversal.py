# Tests for construct_binary_tree_from_inorder_and_postorder_traversal.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from construct_binary_tree_from_inorder_and_postorder_traversal import TreeNode, build_tree


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def level_order(root):
    """The opposite of tree(...)."""
    found, waiting = [], [root]
    for node in waiting:
        found.append(node.val if node else None)
        if node:
            waiting += [node.left, node.right]
    while found and found[-1] is None:
        found.pop()
    return found


def test_example():
    assert level_order(build_tree([9, 3, 15, 20, 7], [9, 15, 7, 20, 3])) == [3, 9, 20, None, None, 15, 7]


def test_one_node():
    assert level_order(build_tree([-1], [-1])) == [-1]


def test_only_left():
    assert level_order(build_tree([3, 2, 1], [3, 2, 1])) == [1, 2, None, 3]


def test_only_right():
    assert level_order(build_tree([1, 2, 3], [3, 2, 1])) == [1, None, 2, None, 3]


def test_more_on_the_left():
    assert level_order(build_tree([4, 2, 5, 1, 3], [4, 5, 2, 3, 1])) == [1, 2, 3, 4, 5]


def test_two_nodes_left():
    assert level_order(build_tree([2, 1], [2, 1])) == [1, 2]


def test_two_nodes_right():
    assert level_order(build_tree([1, 2], [2, 1])) == [1, None, 2]


def test_completely_full():
    assert level_order(build_tree([4, 2, 5, 1, 6, 3, 7], [4, 5, 2, 6, 7, 3, 1])) == [1, 2, 3, 4, 5, 6, 7]


def test_left_and_then_right():
    assert level_order(build_tree([2, 3, 1], [3, 2, 1])) == [1, 2, None, None, 3]


def test_right_and_then_left():
    assert level_order(build_tree([1, 3, 2], [3, 2, 1])) == [1, None, 2, 3]


def test_random_1():
    assert level_order(build_tree([13, -6], [-6, 13])) == [13, None, -6]


def test_random_2():
    assert level_order(build_tree([12, 35, -20, 38, 8], [12, -20, 38, 35, 8])) == [8, 35, None, 12, 38, None, None, -20]


def test_random_3():
    assert level_order(build_tree([14, -5, 26, 30, -12, -2], [14, -5, 26, -12, 30, -2])) == [-2, 30, None, 26, -12, -5, None, None, None, 14]


def test_random_4():
    assert level_order(build_tree([5, 23, -19], [23, 5, -19])) == [-19, 5, None, None, 23]


def test_random_5():
    assert level_order(build_tree([6, 25], [25, 6])) == [6, None, 25]


def test_random_6():
    assert level_order(build_tree([23, -5, 27, -18, 31, 29], [23, -5, 29, 31, -18, 27])) == [27, -5, -18, 23, None, None, 31, None, None, None, 29]


def test_random_7():
    assert level_order(build_tree([-3, 5, 37, 19, 34], [19, 34, 37, 5, -3])) == [-3, None, 5, None, 37, None, 34, 19]


def test_random_8():
    assert level_order(build_tree([-17, -13, 27, 1], [-17, 1, 27, -13])) == [-13, -17, 27, None, None, None, 1]


def test_random_9():
    assert level_order(build_tree([18, 13, 16], [18, 16, 13])) == [13, 18, 16]


def test_random_10():
    assert level_order(build_tree([18, -16, 24, 0, -2, 39, 2, 16, -17], [18, 0, 24, -2, 39, -16, 16, -17, 2])) == [2, -16, -17, 18, 39, 16, None, None, None, -2, None, None, None, 24, None, None, 0]


def test_random_11():
    assert level_order(build_tree([23, -13, -16, 31, 17, 40, 1], [-16, -13, 40, 1, 17, 31, 23])) == [23, None, 31, -13, 17, None, -16, None, 1, None, None, 40]


def test_random_12():
    assert level_order(build_tree([1, -2, -18, 6], [-2, -18, 6, 1])) == [1, None, 6, -18, None, -2]


def test_random_13():
    assert level_order(build_tree([-6, 31, 34, 27, 8], [34, 27, 31, 8, -6])) == [-6, None, 8, 31, None, None, 27, 34]


def test_random_14():
    assert level_order(build_tree([39, 0, 25, 22, -18], [0, 25, 22, 39, -18])) == [-18, 39, None, None, 22, 25, None, 0]


def test_random_15():
    assert level_order(build_tree([-20, -5], [-5, -20])) == [-20, None, -5]


def test_random_16():
    assert level_order(build_tree([24, -17, 16, -7, 32, -8, -10, 15, 3], [16, -17, 32, -8, 15, -10, 3, -7, 24])) == [24, None, -7, -17, 3, None, 16, -10, None, None, None, -8, 15, 32]


def test_random_17():
    assert level_order(build_tree([9, 7], [9, 7])) == [7, 9]


def test_random_18():
    assert level_order(build_tree([38, 8, 10], [10, 8, 38])) == [38, None, 8, None, 10]


def test_random_19():
    assert level_order(build_tree([6, 9, 0, 17, 24, 36, -14, -18, 4], [9, 6, 0, 24, 4, -18, -14, 36, 17])) == [17, 0, 36, 6, None, 24, -14, None, 9, None, None, None, -18, None, None, None, 4]


def test_random_20():
    assert level_order(build_tree([39, 3, 8, 7, 9], [8, 3, 9, 7, 39])) == [39, None, 7, 3, 9, None, 8]


def test_random_21():
    assert level_order(build_tree([20, 2, 0, 27, -19, -18, 40], [-19, 27, 0, 2, 20, 40, -18])) == [-18, 20, 40, None, 2, None, None, None, 0, None, 27, None, -19]


def test_random_22():
    assert level_order(build_tree([12, 40, 24, -15, 13, 38, 22], [12, 24, 13, 38, -15, 22, 40])) == [40, 12, 22, None, None, -15, None, 24, 38, None, None, 13]


def test_random_23():
    assert level_order(build_tree([27, 38, 35, -13, 6, 16], [38, 6, 16, -13, 35, 27])) == [27, None, 35, 38, -13, None, None, None, 16, 6]


def test_random_24():
    assert level_order(build_tree([-13, 20, 5, 32, 2, 15, 4], [-13, 20, 32, 5, 4, 15, 2])) == [2, 5, 15, 20, 32, None, 4, -13]


def test_random_25():
    assert level_order(build_tree([8, -4, -15, 33, -18, -8, 15], [33, -15, -8, 15, -18, -4, 8])) == [8, None, -4, None, -18, -15, 15, None, 33, -8]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_node, test_only_left, test_only_right, test_more_on_the_left,
             test_two_nodes_left, test_two_nodes_right, test_completely_full, test_left_and_then_right,
             test_right_and_then_left, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
