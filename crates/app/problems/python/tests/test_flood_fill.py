# Tests for flood_fill.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from flood_fill import flood_fill


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(flood_fill([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2)) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]


def test_already_that_color():
    assert plain(flood_fill([[0, 0, 0], [0, 0, 0]], 0, 0, 0)) == [[0, 0, 0], [0, 0, 0]]


def test_corners_dont_connect():
    assert plain(flood_fill([[1, 0], [0, 1]], 0, 0, 5)) == [[5, 0], [0, 1]]


def test_one_pixel():
    assert plain(flood_fill([[3]], 0, 0, 4)) == [[4]]


def test_around_a_wall():
    assert plain(flood_fill([[1, 0, 1], [1, 0, 1], [1, 1, 1]], 0, 0, 7)) == [[7, 0, 7], [7, 0, 7], [7, 7, 7]]


def test_wide_picture():
    assert plain(flood_fill([[1, 1, 1, 1], [0, 0, 0, 1]], 1, 3, 2)) == [[2, 2, 2, 2], [0, 0, 0, 2]]


def test_everything():
    assert plain(flood_fill([[1, 1], [1, 1]], 0, 1, 3)) == [[3, 3], [3, 3]]


def test_new_color_is_already_nearby():
    assert plain(flood_fill([[1, 2, 1]], 0, 0, 2)) == [[2, 2, 1]]


def test_one_column():
    assert plain(flood_fill([[1], [1], [0], [1]], 1, 0, 9)) == [[9], [9], [0], [1]]


def test_random_1():
    assert plain(flood_fill([[1, 1, 1, 1], [0, 1, 1, 1], [1, 1, 1, 0], [0, 1, 0, 1]], 2, 1, 1)) == [[1, 1, 1, 1], [0, 1, 1, 1], [1, 1, 1, 0], [0, 1, 0, 1]]


def test_random_2():
    assert plain(flood_fill([[0, 1, 1, 1], [1, 1, 1, 0], [0, 1, 0, 1]], 2, 3, 3)) == [[0, 1, 1, 1], [1, 1, 1, 0], [0, 1, 0, 3]]


def test_random_3():
    assert plain(flood_fill([[1, 1, 0], [0, 1, 0], [1, 0, 1], [1, 1, 0]], 3, 1, 0)) == [[1, 1, 0], [0, 1, 0], [0, 0, 1], [0, 0, 0]]


def test_random_4():
    assert plain(flood_fill([[1, 0, 1, 0], [1, 0, 0, 1], [1, 1, 0, 1], [1, 1, 0, 1]], 1, 0, 3)) == [[3, 0, 1, 0], [3, 0, 0, 1], [3, 3, 0, 1], [3, 3, 0, 1]]


def test_random_5():
    assert plain(flood_fill([[1], [0], [1], [1]], 2, 0, 2)) == [[1], [0], [2], [2]]


def test_random_6():
    assert plain(flood_fill([[1, 1], [1, 1], [0, 1]], 0, 1, 2)) == [[2, 2], [2, 2], [0, 2]]


def test_random_7():
    assert plain(flood_fill([[1], [1]], 0, 0, 0)) == [[0], [0]]


def test_random_8():
    assert plain(flood_fill([[1, 1, 1]], 0, 1, 2)) == [[2, 2, 2]]


def test_random_9():
    assert plain(flood_fill([[1, 1, 1], [0, 1, 1], [0, 0, 1], [1, 1, 1]], 1, 2, 3)) == [[3, 3, 3], [0, 3, 3], [0, 0, 3], [3, 3, 3]]


def test_random_10():
    assert plain(flood_fill([[1, 1], [0, 1], [1, 1]], 0, 1, 2)) == [[2, 2], [0, 2], [2, 2]]


def test_random_11():
    assert plain(flood_fill([[1, 1, 1]], 0, 0, 2)) == [[2, 2, 2]]


def test_random_12():
    assert plain(flood_fill([[1, 0, 0, 1], [0, 1, 0, 1], [1, 1, 0, 1], [1, 1, 0, 0]], 0, 2, 3)) == [[1, 3, 3, 1], [0, 1, 3, 1], [1, 1, 3, 1], [1, 1, 3, 3]]


def test_random_13():
    assert plain(flood_fill([[0, 1, 1, 1], [0, 0, 0, 1], [1, 1, 0, 0]], 1, 0, 3)) == [[3, 1, 1, 1], [3, 3, 3, 1], [1, 1, 3, 3]]


def test_random_14():
    assert plain(flood_fill([[1], [1], [1], [1]], 2, 0, 0)) == [[0], [0], [0], [0]]


def test_random_15():
    assert plain(flood_fill([[1, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]], 3, 0, 2)) == [[1, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [2, 1, 1, 1]]


def test_random_16():
    assert plain(flood_fill([[1, 1, 1, 1]], 0, 2, 2)) == [[2, 2, 2, 2]]


def test_random_17():
    assert plain(flood_fill([[1, 1], [1, 1]], 1, 1, 3)) == [[3, 3], [3, 3]]


def test_random_18():
    assert plain(flood_fill([[1, 1], [1, 1], [1, 1], [0, 1]], 2, 0, 2)) == [[2, 2], [2, 2], [2, 2], [0, 2]]


def test_random_19():
    assert plain(flood_fill([[1]], 0, 0, 3)) == [[3]]


def test_random_20():
    assert plain(flood_fill([[1, 1], [1, 1], [1, 0]], 2, 1, 3)) == [[1, 1], [1, 1], [1, 3]]


def test_random_21():
    assert plain(flood_fill([[1, 1, 0], [1, 1, 1]], 0, 0, 2)) == [[2, 2, 0], [2, 2, 2]]


def test_random_22():
    assert plain(flood_fill([[1, 0], [0, 1], [0, 1], [1, 1]], 1, 0, 1)) == [[1, 0], [1, 1], [1, 1], [1, 1]]


def test_random_23():
    assert plain(flood_fill([[1], [1], [1], [1]], 1, 0, 3)) == [[3], [3], [3], [3]]


def test_random_24():
    assert plain(flood_fill([[1, 0, 0, 1]], 0, 2, 2)) == [[1, 2, 2, 1]]


def test_random_25():
    assert plain(flood_fill([[1, 1, 0, 1], [0, 1, 0, 1], [1, 1, 1, 0], [1, 1, 0, 1]], 3, 0, 0)) == [[0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 1]]


def test_every_call_starts_fresh():
    tests = [test_example, test_already_that_color, test_corners_dont_connect, test_one_pixel,
             test_around_a_wall, test_wide_picture, test_everything, test_new_color_is_already_nearby,
             test_one_column, test_random_1, test_random_2, test_random_3, test_random_4, test_random_5,
             test_random_6, test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
