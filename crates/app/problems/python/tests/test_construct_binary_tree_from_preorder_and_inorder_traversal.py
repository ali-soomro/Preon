# Tests for construct_binary_tree_from_preorder_and_inorder_traversal.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from construct_binary_tree_from_preorder_and_inorder_traversal import build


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
    assert level_order(build([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == [3, 9, 20, None, None, 15, 7]


def test_one_node():
    assert level_order(build([-1], [-1])) == [-1]


def test_only_left():
    assert level_order(build([1, 2, 3], [3, 2, 1])) == [1, 2, None, 3]


def test_only_right():
    assert level_order(build([1, 2, 3], [1, 2, 3])) == [1, None, 2, None, 3]


def test_seven_nodes():
    assert level_order(build([1, 2, 4, 5, 3, 6, 7], [4, 2, 5, 1, 6, 3, 7])) == [1, 2, 3, 4, 5, 6, 7]


def test_three_nodes():
    assert level_order(build([1, 2, 3], [2, 1, 3])) == [1, 2, 3]


def test_one_on_the_left():
    assert level_order(build([1, 2], [2, 1])) == [1, 2]


def test_one_on_the_right():
    assert level_order(build([1, 2], [1, 2])) == [1, None, 2]


def test_zigzag():
    assert level_order(build([1, 2, 3, 4], [2, 4, 3, 1])) == [1, 2, None, None, 3, 4]


def test_gap_on_the_left():
    assert level_order(build([5, 3, 4, 8], [3, 4, 5, 8])) == [5, 3, 8, None, 4]


def test_random_1():
    assert level_order(build([5, 36, 34, 23, 30, 26, 15], [30, 23, 34, 36, 5, 15, 26])) == [5, 36, 26, 34, None, 15, None, 23, None, None, None, 30]


def test_random_2():
    assert level_order(build([4, 37], [4, 37])) == [4, None, 37]


def test_random_3():
    assert level_order(build([-13, -3, 27, 31, 14, 29], [31, 27, 14, 29, -3, -13])) == [-13, -3, None, 27, None, 31, 14, None, None, None, 29]


def test_random_4():
    assert level_order(build([-10, 3, 34, -20], [3, 34, -10, -20])) == [-10, 3, -20, None, 34]


def test_random_5():
    assert level_order(build([37, 27, 30, 17, -19, -18], [37, 17, -19, 30, 27, -18])) == [37, None, 27, 30, -18, 17, None, None, None, None, -19]


def test_random_6():
    assert level_order(build([-12, -1, -3, 25, 6, 26, 23, 21, 31], [-3, 25, -1, 6, -12, 21, 23, 31, 26])) == [-12, -1, 26, -3, 6, 23, None, None, 25, None, None, 21, 31]


def test_random_7():
    assert level_order(build([12, -14, 24, 6, -6, 34], [-14, 24, 12, 34, -6, 6])) == [12, -14, 6, None, 24, -6, None, None, None, 34]


def test_random_8():
    assert level_order(build([37, -10, 11, -11, 19, -2, -15, 35], [11, -10, -2, 19, 35, -15, -11, 37])) == [37, -10, None, 11, -11, None, None, 19, None, -2, -15, None, None, 35]


def test_random_9():
    assert level_order(build([-12, 38, 8, 7, -16, -1, 30, 22, 32], [8, -16, 7, 38, -1, -12, 30, 22, 32])) == [-12, 38, 30, 8, -1, None, 22, None, 7, None, None, None, 32, -16]


def test_random_10():
    assert level_order(build([28, 14, 3, 18, -13, -16, 17], [28, -13, -16, 18, 3, 14, 17])) == [28, None, 14, 3, 17, 18, None, None, None, -13, None, None, -16]


def test_random_11():
    assert level_order(build([18, 0], [18, 0])) == [18, None, 0]


def test_random_12():
    assert level_order(build([-8, 35, 7], [-8, 7, 35])) == [-8, None, 35, 7]


def test_random_13():
    assert level_order(build([-14, 36, 13, 32, 6, 9, 15], [36, 13, 32, -14, 9, 6, 15])) == [-14, 36, 6, None, 13, 9, 15, None, 32]


def test_random_14():
    assert level_order(build([-17, 9, -5, 24, -14, 18], [9, -17, -5, -14, 24, 18])) == [-17, 9, -5, None, None, None, 24, -14, 18]


def test_random_15():
    assert level_order(build([17, 20, 39, 35], [39, 20, 17, 35])) == [17, 20, 35, 39]


def test_random_16():
    assert level_order(build([34, -19, 37, 35, -20, -15, 13, 25, 1], [37, -15, -20, 13, 35, -19, 25, 34, 1])) == [34, -19, 1, 37, 25, None, None, None, 35, None, None, -20, None, -15, 13]


def test_random_17():
    assert level_order(build([24, 21], [24, 21])) == [24, None, 21]


def test_random_18():
    assert level_order(build([0, 9], [0, 9])) == [0, None, 9]


def test_random_19():
    assert level_order(build([3, 37, 40, 24], [3, 37, 24, 40])) == [3, None, 37, None, 40, 24]


def test_random_20():
    assert level_order(build([-1, 24, -5, -18, 7], [24, -5, -18, -1, 7])) == [-1, 24, 7, None, -5, None, None, None, -18]


def test_random_21():
    assert level_order(build([-7, 36], [36, -7])) == [-7, 36]


def test_random_22():
    assert level_order(build([-10, 26, 24, 3, -20, 11, -12, 38, 5], [3, 24, 11, -20, -12, 26, -10, 5, 38])) == [-10, 26, 38, 24, None, 5, None, 3, -20, None, None, None, None, 11, -12]


def test_random_23():
    assert level_order(build([35, 7, 22, 40, 25, -20, 12], [22, 7, 35, 25, 40, 12, -20])) == [35, 7, 40, 22, None, 25, -20, None, None, None, None, 12]


def test_random_24():
    assert level_order(build([28, 8, -13, -16, -3, 21], [8, 28, -13, 21, -3, -16])) == [28, 8, -13, None, None, None, -16, -3, None, 21]


def test_random_25():
    assert level_order(build([-12, -1, 21], [-12, -1, 21])) == [-12, None, -1, None, 21]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_node, test_only_left, test_only_right, test_seven_nodes,
             test_three_nodes, test_one_on_the_left, test_one_on_the_right, test_zigzag,
             test_gap_on_the_left, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
