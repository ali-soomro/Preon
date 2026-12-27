# Tests for k_closest_points_to_origin.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from k_closest_points_to_origin import closest


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(sorted(closest([[1, 3], [-2, 2]], 1))) == [[-2, 2]]


def test_two_points():
    assert plain(sorted(closest([[3, 3], [5, -1], [-2, 4]], 2))) == [[-2, 4], [3, 3]]


def test_all_of_them():
    assert plain(sorted(closest([[1, 1], [0, 0]], 2))) == [[0, 0], [1, 1]]


def test_straight_line_distance():
    assert plain(sorted(closest([[3, 3], [0, 5]], 1))) == [[3, 3]]


def test_both_numbers_count():
    assert plain(sorted(closest([[4, 4], [0, 5]], 1))) == [[0, 5]]


def test_equally_far():
    assert plain(sorted(closest([[0, 1], [5, 5], [1, 0]], 2))) == [[0, 1], [1, 0]]


def test_the_origin_itself():
    assert plain(sorted(closest([[1, 0], [0, 0], [0, 1]], 1))) == [[0, 0]]


def test_same_point_twice():
    assert plain(sorted(closest([[2, 2], [9, 9], [2, 2]], 2))) == [[2, 2], [2, 2]]


def test_negative_is_just_as_far():
    assert plain(sorted(closest([[-5, 0], [4, 0], [0, -3]], 2))) == [[0, -3], [4, 0]]


def test_random_1():
    assert plain(sorted(closest([[-3, 7], [0, -2], [-1, 1], [-3, -7]], 2))) == [[-1, 1], [0, -2]]


def test_random_2():
    assert plain(sorted(closest([[6, 3], [3, -9], [-1, -4], [4, -6], [0, -6], [1, 7]], 2))) == [[-1, -4], [0, -6]]


def test_random_3():
    assert plain(sorted(closest([[-7, -4], [4, -8], [3, -8]], 3))) == [[-7, -4], [3, -8], [4, -8]]


def test_random_4():
    assert plain(sorted(closest([[-1, 5], [-8, -7], [-9, 9]], 1))) == [[-1, 5]]


def test_random_5():
    assert plain(sorted(closest([[1, -3], [-1, -8], [-3, 9], [5, -6], [-1, 2], [-9, -2]], 1))) == [[-1, 2]]


def test_random_6():
    assert plain(sorted(closest([[0, -6], [9, -6]], 2))) == [[0, -6], [9, -6]]


def test_random_7():
    assert plain(sorted(closest([[-6, -5], [-7, 6]], 2))) == [[-7, 6], [-6, -5]]


def test_random_8():
    assert plain(sorted(closest([[-1, -6], [8, -9], [8, 5], [2, 4], [-1, -3], [-6, 1], [-5, -6]], 7))) == [[-6, 1], [-5, -6], [-1, -6], [-1, -3], [2, 4], [8, -9], [8, 5]]


def test_random_9():
    assert plain(sorted(closest([[-5, 0], [2, 3], [4, 5], [0, -9]], 2))) == [[-5, 0], [2, 3]]


def test_random_10():
    assert plain(sorted(closest([[3, 6], [6, -9], [-2, -2], [-9, 9], [3, 1], [-2, 9], [6, 8]], 6))) == [[-2, -2], [-2, 9], [3, 1], [3, 6], [6, -9], [6, 8]]


def test_random_11():
    assert plain(sorted(closest([[7, 2], [3, 8]], 1))) == [[7, 2]]


def test_random_12():
    assert plain(sorted(closest([[8, 9], [2, -5]], 2))) == [[2, -5], [8, 9]]


def test_random_13():
    assert plain(sorted(closest([[-8, 5], [2, -6], [-4, 6]], 3))) == [[-8, 5], [-4, 6], [2, -6]]


def test_random_14():
    assert plain(sorted(closest([[2, -2], [8, 0], [0, 0]], 1))) == [[0, 0]]


def test_random_15():
    assert plain(sorted(closest([[5, -8], [5, -7], [9, 9], [0, 1], [-1, -8]], 4))) == [[-1, -8], [0, 1], [5, -8], [5, -7]]


def test_random_16():
    assert plain(sorted(closest([[-1, -8], [-5, 5], [2, -7], [8, 6]], 3))) == [[-5, 5], [-1, -8], [2, -7]]


def test_random_17():
    assert plain(sorted(closest([[4, -8], [1, 6], [9, -2], [0, 7]], 2))) == [[0, 7], [1, 6]]


def test_random_18():
    assert plain(sorted(closest([[-5, -8], [0, -9], [8, 8], [9, -7], [-7, -1]], 2))) == [[-7, -1], [0, -9]]


def test_random_19():
    assert plain(sorted(closest([[-1, -5], [-7, 0], [-8, 3], [-9, 2], [-6, 2], [-1, -6], [-6, 6]], 5))) == [[-7, 0], [-6, 2], [-6, 6], [-1, -6], [-1, -5]]


def test_random_20():
    assert plain(sorted(closest([[8, 3], [-7, 1], [5, 1]], 2))) == [[-7, 1], [5, 1]]


def test_random_21():
    assert plain(sorted(closest([[3, -5], [3, 6], [2, -9]], 2))) == [[3, -5], [3, 6]]


def test_random_22():
    assert plain(sorted(closest([[2, 5], [-1, -3], [6, -9], [-8, -6], [-4, 1]], 4))) == [[-8, -6], [-4, 1], [-1, -3], [2, 5]]


def test_random_23():
    assert plain(sorted(closest([[7, -8], [-3, -7], [4, -6], [-2, -4], [-7, -5]], 2))) == [[-2, -4], [4, -6]]


def test_random_24():
    assert plain(sorted(closest([[2, -8], [1, -9], [5, 4], [2, -1]], 1))) == [[2, -1]]


def test_random_25():
    assert plain(sorted(closest([[-6, 0], [7, 6]], 1))) == [[-6, 0]]


def test_every_call_starts_fresh():
    tests = [test_example, test_two_points, test_all_of_them, test_straight_line_distance,
             test_both_numbers_count, test_equally_far, test_the_origin_itself, test_same_point_twice,
             test_negative_is_just_as_far, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
