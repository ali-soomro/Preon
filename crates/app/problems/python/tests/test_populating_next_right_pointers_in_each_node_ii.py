# Tests for populating_next_right_pointers_in_each_node_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from populating_next_right_pointers_in_each_node_ii import Node, connect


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


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(levels(connect(build(1, 2, 3, 4, 5, None, 7)))) == [[1], [2, 3], [4, 5, 7]]


def test_one_node():
    assert plain(levels(connect(build(1)))) == [[1]]


def test_gap_in_the_middle():
    assert plain(levels(connect(build(1, 2, 3, 4, None, None, 5)))) == [[1], [2, 3], [4, 5]]


def test_only_right():
    assert plain(levels(connect(build(1, None, 2, None, 3)))) == [[1], [2], [3]]


def test_big_gap():
    assert plain(levels(connect(build(1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8)))) == [[1], [2, 3], [4, 5, 6], [7, 8]]


def test_empty_or_not():
    assert connect(None) is None
    assert levels(connect(build(1, 2))) == [[1], [2]]


def test_far_apart_on_the_last_level():
    assert plain(levels(connect(build(1, 2, 3, 4, 5, 6, 7, 8, None, None, None, None, None, None, 9)))) == [[1], [2, 3], [4, 5, 6, 7], [8, 9]]


def test_completely_full():
    assert plain(levels(connect(build(1, 2, 3, 4, 5, 6, 7)))) == [[1], [2, 3], [4, 5, 6, 7]]


def test_only_left():
    assert plain(levels(connect(build(1, 2, None, 3)))) == [[1], [2], [3]]


def test_children_of_the_right_one_only():
    assert plain(levels(connect(build(1, 2, 3, None, None, 4, 5)))) == [[1], [2, 3], [4, 5]]


def test_over_two_gaps():
    assert plain(levels(connect(build(1, 2, 3, 4, 5, 6, 7, 8, None, None, None, None, None, 9)))) == [[1], [2, 3], [4, 5, 6, 7], [8, 9]]


def test_equal_values():
    assert plain(levels(connect(build(1, 1, 1, 1, None, None, 1)))) == [[1], [1, 1], [1, 1]]


def test_random_1():
    assert plain(levels(connect(build(1, 2, 5, 3, 4)))) == [[1], [2, 5], [3, 4]]


def test_random_2():
    assert plain(levels(connect(build(1, 2, 3, None, 4, None, None, 5, None, 6, None, 7)))) == [[1], [2, 3], [4], [5], [6], [7]]


def test_random_3():
    assert plain(levels(connect(build(1, 2, None, None, 3)))) == [[1], [2], [3]]


def test_random_4():
    assert plain(levels(connect(build(1, 2, 3, 4)))) == [[1], [2, 3], [4]]


def test_random_5():
    assert plain(levels(connect(build(1, 2, 5, 3, None, None, None, None, 4, 6, 7)))) == [[1], [2, 5], [3], [4], [6, 7]]


def test_random_6():
    assert plain(levels(connect(build(1, 2, None, 3, None, 4)))) == [[1], [2], [3], [4]]


def test_random_7():
    assert plain(levels(connect(build(1, 2, 3, 4, None, None, None, 5)))) == [[1], [2, 3], [4], [5]]


def test_random_8():
    assert plain(levels(connect(build(1, 2, 3, None, None, None, 4, None, 5)))) == [[1], [2, 3], [4], [5]]


def test_random_9():
    assert plain(levels(connect(build(1, 2, 3, 4, None, None, 5, None, None, None, 6, 7)))) == [[1], [2, 3], [4, 5], [6], [7]]


def test_random_10():
    assert plain(levels(connect(build(1, 3, 2, 7, 6, 4, None, None, 8, None, 9, None, 5)))) == [[1], [3, 2], [7, 6, 4], [8, 9, 5]]


def test_random_11():
    assert plain(levels(connect(build(1, None, 2)))) == [[1], [2]]


def test_random_12():
    assert plain(levels(connect(build(1, 2, 3, 4, 5)))) == [[1], [2, 3], [4, 5]]


def test_random_13():
    assert plain(levels(connect(build(1, 2, 4, 3, None, None, 7, 5, None, None, None, 6)))) == [[1], [2, 4], [3, 7], [5], [6]]


def test_random_14():
    assert plain(levels(connect(build(1, 2, 3, None, None, 4, None, 5)))) == [[1], [2, 3], [4], [5]]


def test_random_15():
    assert plain(levels(connect(build(1, 2)))) == [[1], [2]]


def test_random_16():
    assert plain(levels(connect(build(1, 3, 2, 5, None, 4, None, 6, None, None, None, 7)))) == [[1], [3, 2], [5, 4], [6], [7]]


def test_random_17():
    assert plain(levels(connect(build(1, 2, None, None, 3, None, 4)))) == [[1], [2], [3], [4]]


def test_random_18():
    assert plain(levels(connect(build(1, None, 2, 4, 3, 7, 9, 5, None, None, None, None, None, None, 6, 8)))) == [[1], [2], [4, 3], [7, 9, 5], [6], [8]]


def test_random_19():
    assert plain(levels(connect(build(1, 3, 2)))) == [[1], [3, 2]]


def test_random_20():
    assert plain(levels(connect(build(1, 3, 2, 5, 4, 8, None, None, None, 6, None, None, None, 7)))) == [[1], [3, 2], [5, 4, 8], [6], [7]]


def test_random_21():
    assert plain(levels(connect(build(1, 3, 2, 6, 4, 5, None, None, 7, 8)))) == [[1], [3, 2], [6, 4, 5], [7, 8]]


def test_random_22():
    assert plain(levels(connect(build(1, 4, 2, 8, 6, 3, None, None, None, None, 7, None, 5)))) == [[1], [4, 2], [8, 6, 3], [7, 5]]


def test_random_23():
    assert plain(levels(connect(build(1, 2, None, 3, None, 7, 4, None, 10, 5, 8, None, None, 6, None, None, None, 9)))) == [[1], [2], [3], [7, 4], [10, 5, 8], [6], [9]]


def test_random_24():
    assert plain(levels(connect(build(1, None, 2, 3, 4)))) == [[1], [2], [3, 4]]


def test_random_25():
    assert plain(levels(connect(build(1, 3, 2, None, None, None, 4, 5, None, None, 6)))) == [[1], [3, 2], [4], [5], [6]]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_node, test_gap_in_the_middle, test_only_right, test_big_gap,
             test_empty_or_not, test_far_apart_on_the_last_level, test_completely_full, test_only_left,
             test_children_of_the_right_one_only, test_over_two_gaps, test_equal_values, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
