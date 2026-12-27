# Tests for merge_intervals.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from merge_intervals import merge


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(merge([[1, 3], [2, 6], [8, 10], [15, 18]])) == [[1, 6], [8, 10], [15, 18]]


def test_touching():
    assert plain(merge([[1, 4], [4, 5]])) == [[1, 5]]


def test_one_inside_another():
    assert plain(merge([[1, 9], [2, 3]])) == [[1, 9]]


def test_not_in_order():
    assert plain(merge([[6, 8], [1, 2], [7, 9]])) == [[1, 2], [6, 9]]


def test_one_interval():
    assert plain(merge([[3, 3]])) == [[3, 3]]


def test_chain():
    assert plain(merge([[1, 3], [5, 7], [2, 5]])) == [[1, 7]]


def test_two_inside_a_big_one():
    assert plain(merge([[1, 9], [2, 3], [4, 5]])) == [[1, 9]]


def test_big_one_comes_last():
    assert plain(merge([[2, 3], [4, 5], [1, 9]])) == [[1, 9]]


def test_next_to_each_other():
    assert plain(merge([[1, 2], [3, 4]])) == [[1, 2], [3, 4]]


def test_exactly_the_same():
    assert plain(merge([[2, 5], [2, 5]])) == [[2, 5]]


def test_same_start():
    assert plain(merge([[1, 2], [1, 7], [1, 4]])) == [[1, 7]]


def test_last_one_joins_all():
    assert plain(merge([[1, 2], [5, 6], [9, 10], [2, 9]])) == [[1, 10]]


def test_points():
    assert plain(merge([[4, 4], [2, 2], [4, 4], [3, 3]])) == [[2, 2], [3, 3], [4, 4]]


def test_negative_numbers():
    assert plain(merge([[-1, 3], [-10, -5], [-6, -2]])) == [[-10, -2], [-1, 3]]


def test_random_1():
    assert plain(merge([[10, 15], [1, 2], [10, 12], [0, 8], [8, 11], [8, 13], [26, 30]])) == [[0, 15], [26, 30]]


def test_random_2():
    assert plain(merge([[6, 7], [25, 25], [3, 6], [18, 18], [17, 19], [5, 9], [1, 4]])) == [[1, 9], [17, 19], [25, 25]]


def test_random_3():
    assert plain(merge([[28, 32], [13, 16]])) == [[13, 16], [28, 32]]


def test_random_4():
    assert plain(merge([[20, 26], [5, 8], [6, 12], [30, 35], [19, 25], [15, 20], [19, 24]])) == [[5, 12], [15, 26], [30, 35]]


def test_random_5():
    assert plain(merge([[21, 22], [26, 26], [27, 32], [9, 13], [21, 24]])) == [[9, 13], [21, 24], [26, 26], [27, 32]]


def test_random_6():
    assert plain(merge([[22, 25], [27, 27], [15, 22], [30, 36], [4, 12], [20, 25], [5, 13]])) == [[4, 13], [15, 25], [27, 27], [30, 36]]


def test_random_7():
    assert plain(merge([[5, 12], [17, 18]])) == [[5, 12], [17, 18]]


def test_random_8():
    assert plain(merge([[5, 13], [21, 22], [6, 6], [28, 33], [20, 22]])) == [[5, 13], [20, 22], [28, 33]]


def test_random_9():
    assert plain(merge([[13, 21], [28, 29]])) == [[13, 21], [28, 29]]


def test_random_10():
    assert plain(merge([[18, 18], [9, 13], [18, 20], [11, 12]])) == [[9, 13], [18, 20]]


def test_random_11():
    assert plain(merge([[30, 30], [30, 33], [7, 13], [4, 12], [18, 22], [0, 8], [21, 29]])) == [[0, 13], [18, 29], [30, 33]]


def test_random_12():
    assert plain(merge([[4, 10], [9, 13], [11, 17], [9, 15], [0, 6], [22, 25]])) == [[0, 17], [22, 25]]


def test_random_13():
    assert plain(merge([[29, 31], [11, 11], [4, 4], [9, 15], [28, 28], [8, 13]])) == [[4, 4], [8, 15], [28, 28], [29, 31]]


def test_random_14():
    assert plain(merge([[0, 1], [10, 15], [16, 16], [15, 23], [16, 18], [15, 18], [25, 27]])) == [[0, 1], [10, 23], [25, 27]]


def test_random_15():
    assert plain(merge([[13, 21], [0, 4], [30, 35], [6, 11]])) == [[0, 4], [6, 11], [13, 21], [30, 35]]


def test_random_16():
    assert plain(merge([[6, 9], [29, 29], [16, 21]])) == [[6, 9], [16, 21], [29, 29]]


def test_random_17():
    assert plain(merge([[14, 20], [15, 17], [29, 36], [3, 8], [9, 9], [1, 5], [1, 3]])) == [[1, 8], [9, 9], [14, 20], [29, 36]]


def test_random_18():
    assert plain(merge([[30, 30], [14, 21], [24, 29], [3, 10], [28, 31], [22, 24], [1, 9]])) == [[1, 10], [14, 21], [22, 31]]


def test_random_19():
    assert plain(merge([[4, 9], [20, 20], [13, 14]])) == [[4, 9], [13, 14], [20, 20]]


def test_random_20():
    assert plain(merge([[6, 7], [20, 25], [18, 21], [28, 34], [17, 24], [12, 12]])) == [[6, 7], [12, 12], [17, 25], [28, 34]]


def test_random_21():
    assert plain(merge([[23, 31], [22, 26], [0, 8], [17, 21], [7, 10], [12, 18]])) == [[0, 10], [12, 21], [22, 31]]


def test_random_22():
    assert plain(merge([[23, 25], [2, 6], [25, 32]])) == [[2, 6], [23, 32]]


def test_random_23():
    assert plain(merge([[11, 15], [16, 23], [18, 23]])) == [[11, 15], [16, 23]]


def test_random_24():
    assert plain(merge([[15, 17], [2, 7], [21, 27], [5, 5], [5, 13], [12, 19], [1, 7]])) == [[1, 19], [21, 27]]


def test_random_25():
    assert plain(merge([[13, 18], [29, 33], [9, 10], [14, 14], [23, 28], [3, 11]])) == [[3, 11], [13, 18], [23, 28], [29, 33]]


def test_every_call_starts_fresh():
    tests = [test_example, test_touching, test_one_inside_another, test_not_in_order, test_one_interval,
             test_chain, test_two_inside_a_big_one, test_big_one_comes_last, test_next_to_each_other,
             test_exactly_the_same, test_same_start, test_last_one_joins_all, test_points,
             test_negative_numbers, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
