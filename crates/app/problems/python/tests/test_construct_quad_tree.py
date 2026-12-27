# Tests for construct_quad_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from construct_quad_tree import build


def shape(node):
    # A leaf is just its number, and anything else is a list of its four quarters.
    if node.is_leaf:
        return int(node.val)
    return [shape(part) for part in (node.top_left, node.top_right, node.bottom_left, node.bottom_right)]


def described(node):
    # The same as text: "[1, 0, 0, [1, 0, 0, 1]]".
    return str(shape(node))


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(shape(build([[0, 1], [1, 0]]))) == [0, 1, 1, 0]


def test_all_the_same():
    assert shape(build([[1, 1], [1, 1]])) == 1


def test_one_cell():
    assert shape(build([[0]])) == 0


def test_one_quarter_is_mixed():
    assert plain(shape(build([[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]))) == [1, 0, 0, [1, 0, 0, 1]]


def test_eight_by_eight():
    assert plain(shape(build([[1, 1, 1, 1, 0, 0, 0, 0]] * 2 + [[1] * 8] * 2 + [[1, 1, 1, 1, 0, 0, 0, 0]] * 4))) == [1, [0, 0, 1, 1], 1, 0]


def test_only_one_corner_is_mixed():
    assert plain(shape(build([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0], [1, 1, 0, 1]]))) == [1, 1, 1, [1, 0, 0, 1]]


def test_one_cell_with_a_one():
    assert described(build([[1]])) == "1"


def test_all_zeros():
    assert described(build([[0] * 4] * 4)) == "0"


def test_top_and_bottom():
    assert described(build([[1, 1], [0, 0]])) == "[1, 1, 0, 0]"


def test_left_and_right():
    assert described(build([[1, 0], [1, 0]])) == "[1, 0, 1, 0]"


def test_every_quarter_is_mixed():
    assert described(build([[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]])) == "[[0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0]]"


def test_one_different_cell_in_a_big_grid():
    assert described(build([[0] * 8] * 7 + [[0] * 7 + [1]])) == "[0, 0, 0, [0, 0, 0, [0, 0, 0, 1]]]"


def test_random_1():
    assert described(build([[0, 1, 0, 0], [0, 0, 1, 1], [0, 0, 0, 0], [1, 0, 1, 1]])) == '[[0, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 0], [0, 0, 1, 1]]'


def test_random_2():
    assert described(build([[0, 1, 0, 0], [0, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0]])) == '[[0, 1, 0, 1], [0, 0, 1, 1], [1, 0, 1, 0], 0]'


def test_random_3():
    assert described(build([[0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 1, 1], [1, 1, 0, 0]])) == '[[0, 0, 1, 0], 0, [0, 0, 1, 1], [1, 1, 0, 0]]'


def test_random_4():
    assert described(build([[0, 0, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [0, 0, 0, 0]])) == '[[0, 0, 1, 1], [0, 0, 1, 1], [1, 1, 0, 0], [1, 1, 0, 0]]'


def test_random_5():
    assert described(build([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]])) == '0'


def test_random_6():
    assert described(build([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [0, 0, 0, 0]])) == '[1, 1, [1, 1, 0, 0], [1, 1, 0, 0]]'


def test_random_7():
    assert described(build([[0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0]])) == '[[0, 0, [1, 1, 0, 0], [1, 1, 0, 0]], [0, 0, [1, 1, 0, 0], [1, 1, 0, 0]], [1, 1, 0, 0], [1, 1, 0, 0]]'


def test_random_8():
    assert described(build([[0, 0], [0, 0]])) == '0'


def test_random_9():
    assert described(build([[1, 1, 0, 0], [1, 0, 0, 0], [1, 1, 1, 0], [0, 0, 0, 0]])) == '[[1, 1, 1, 0], 0, [1, 1, 0, 0], [1, 0, 0, 0]]'


def test_random_10():
    assert described(build([[0, 1, 1, 0], [0, 1, 0, 1], [0, 0, 0, 1], [1, 1, 1, 0]])) == '[[0, 1, 0, 1], [1, 0, 0, 1], [0, 0, 1, 1], [0, 1, 1, 0]]'


def test_random_11():
    assert described(build([[0, 0, 1, 1], [0, 0, 1, 1], [0, 1, 1, 0], [0, 1, 0, 1]])) == '[0, 1, [0, 1, 0, 1], [1, 0, 0, 1]]'


def test_random_12():
    assert described(build([[0, 0, 0, 1], [0, 0, 1, 1], [1, 1, 0, 0], [1, 1, 0, 0]])) == '[0, [0, 1, 1, 1], 1, 0]'


def test_random_13():
    assert described(build([[1, 0, 0, 0], [1, 0, 1, 1], [1, 1, 1, 1], [1, 1, 0, 0]])) == '[[1, 0, 1, 0], [0, 0, 1, 1], 1, [1, 1, 0, 0]]'


def test_random_14():
    assert described(build([[1, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 1, 1]])) == '[[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]'


def test_random_15():
    assert described(build([[0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1]])) == '[[0, 0, 1, 1], [0, 0, 1, 1], [[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]], [[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]]'


def test_random_16():
    assert described(build([[1, 1], [1, 1]])) == '1'


def test_random_17():
    assert described(build([[1, 0], [1, 1]])) == '[1, 0, 1, 1]'


def test_random_18():
    assert described(build([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]])) == '1'


def test_random_19():
    assert described(build([[1, 0], [1, 0]])) == '[1, 0, 1, 0]'


def test_random_20():
    assert described(build([[0, 0, 0, 0], [1, 1, 1, 1], [1, 1, 0, 0], [1, 1, 1, 1]])) == '[[0, 0, 1, 1], [0, 0, 1, 1], 1, [0, 0, 1, 1]]'


def test_random_21():
    assert described(build([[0, 1], [0, 0]])) == '[0, 1, 0, 0]'


def test_random_22():
    assert described(build([[1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [1, 1, 0, 1]])) == '[[1, 1, 0, 0], 0, [0, 0, 1, 1], [0, 1, 0, 1]]'


def test_random_23():
    assert described(build([[0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1]])) == '[[[0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1]], [[0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1]], [0, 0, 1, 1], [0, 0, 1, 1]]'


def test_random_24():
    assert described(build([[0, 0, 0, 0], [1, 1, 0, 0], [1, 1, 0, 1], [1, 1, 1, 0]])) == '[[0, 0, 1, 1], 0, 1, [0, 1, 1, 0]]'


def test_random_25():
    assert described(build([[0, 1, 0, 1], [0, 0, 1, 1], [1, 1, 1, 0], [0, 0, 0, 1]])) == '[[0, 1, 0, 0], [0, 1, 1, 1], [1, 1, 0, 0], [1, 0, 0, 1]]'


def test_every_call_starts_fresh():
    tests = [test_one_cell_with_a_one, test_all_zeros, test_top_and_bottom, test_left_and_right,
             test_every_quarter_is_mixed, test_one_different_cell_in_a_big_grid, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
