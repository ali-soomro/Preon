# Tests for insert_interval.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from insert_interval import insert


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(insert([[1, 3], [6, 9]], [2, 5])) == [[1, 5], [6, 9]]


def test_joins_several():
    assert plain(insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8])) == [[1, 2], [3, 10], [12, 16]]


def test_first_one():
    assert plain(insert([], [5, 7])) == [[5, 7]]


def test_fits_inside():
    assert plain(insert([[1, 9]], [2, 3])) == [[1, 9]]


def test_at_the_start():
    assert plain(insert([[5, 6]], [1, 2])) == [[1, 2], [5, 6]]


def test_at_the_end():
    assert plain(insert([[1, 2]], [5, 6])) == [[1, 2], [5, 6]]


def test_touching():
    assert plain(insert([[1, 2], [6, 8]], [2, 6])) == [[1, 8]]


def test_new_one_starts_earlier():
    assert plain(insert([[3, 5]], [1, 4])) == [[1, 5]]


def test_in_between():
    assert plain(insert([[1, 2], [8, 9], [12, 14]], [4, 5])) == [[1, 2], [4, 5], [8, 9], [12, 14]]


def test_covers_everything():
    assert plain(insert([[2, 3], [5, 6]], [1, 9])) == [[1, 9]]


def test_exactly_the_same():
    assert plain(insert([[1, 5]], [1, 5])) == [[1, 5]]


def test_touches_only_the_one_before():
    assert plain(insert([[1, 2], [5, 6]], [2, 3])) == [[1, 3], [5, 6]]


def test_touches_only_the_one_after():
    assert plain(insert([[1, 2], [5, 6]], [4, 5])) == [[1, 2], [4, 6]]


def test_one_point():
    assert plain(insert([[1, 2], [5, 6]], [3, 3])) == [[1, 2], [3, 3], [5, 6]]


def test_random_1():
    assert plain(insert([[14, 21]], [8, 12])) == [[8, 12], [14, 21]]


def test_random_2():
    assert plain(insert([[1, 3], [15, 17], [33, 40]], [10, 20])) == [[1, 3], [10, 20], [33, 40]]


def test_random_3():
    assert plain(insert([[2, 5], [9, 13], [16, 17], [19, 36]], [15, 22])) == [[2, 5], [9, 13], [15, 36]]


def test_random_4():
    assert plain(insert([], [31, 41])) == [[31, 41]]


def test_random_5():
    assert plain(insert([[5, 20], [24, 31]], [27, 30])) == [[5, 20], [24, 31]]


def test_random_6():
    assert plain(insert([[1, 12], [20, 21], [23, 24], [27, 28]], [17, 27])) == [[1, 12], [17, 28]]


def test_random_7():
    assert plain(insert([[2, 4], [19, 30]], [11, 23])) == [[2, 4], [11, 30]]


def test_random_8():
    assert plain(insert([[1, 4], [9, 18], [19, 35]], [36, 47])) == [[1, 4], [9, 18], [19, 35], [36, 47]]


def test_random_9():
    assert plain(insert([[1, 6], [15, 16], [26, 27], [33, 35], [36, 38]], [16, 19])) == [[1, 6], [15, 19], [26, 27], [33, 35], [36, 38]]


def test_random_10():
    assert plain(insert([[0, 9], [19, 21], [23, 35]], [33, 44])) == [[0, 9], [19, 21], [23, 44]]


def test_random_11():
    assert plain(insert([[2, 3], [5, 8], [10, 27]], [26, 29])) == [[2, 3], [5, 8], [10, 29]]


def test_random_12():
    assert plain(insert([], [30, 38])) == [[30, 38]]


def test_random_13():
    assert plain(insert([[12, 18]], [31, 40])) == [[12, 18], [31, 40]]


def test_random_14():
    assert plain(insert([[0, 4], [7, 25], [34, 39]], [12, 13])) == [[0, 4], [7, 25], [34, 39]]


def test_random_15():
    assert plain(insert([[6, 13], [17, 30], [32, 33]], [0, 7])) == [[0, 13], [17, 30], [32, 33]]


def test_random_16():
    assert plain(insert([[28, 30]], [7, 8])) == [[7, 8], [28, 30]]


def test_random_17():
    assert plain(insert([], [5, 5])) == [[5, 5]]


def test_random_18():
    assert plain(insert([[7, 12], [13, 14], [24, 30], [31, 37], [38, 39]], [24, 32])) == [[7, 12], [13, 14], [24, 37], [38, 39]]


def test_random_19():
    assert plain(insert([[2, 23]], [37, 45])) == [[2, 23], [37, 45]]


def test_random_20():
    assert plain(insert([[2, 6], [32, 40]], [33, 36])) == [[2, 6], [32, 40]]


def test_random_21():
    assert plain(insert([[2, 7], [9, 12], [13, 15], [25, 38]], [32, 32])) == [[2, 7], [9, 12], [13, 15], [25, 38]]


def test_random_22():
    assert plain(insert([[0, 2], [5, 6], [16, 19], [27, 28]], [4, 12])) == [[0, 2], [4, 12], [16, 19], [27, 28]]


def test_random_23():
    assert plain(insert([[11, 12]], [29, 36])) == [[11, 12], [29, 36]]


def test_random_24():
    assert plain(insert([[7, 8], [11, 12], [15, 18], [30, 33]], [2, 9])) == [[2, 9], [11, 12], [15, 18], [30, 33]]


def test_random_25():
    assert plain(insert([[1, 20], [29, 35]], [6, 10])) == [[1, 20], [29, 35]]


def test_every_call_starts_fresh():
    tests = [test_example, test_joins_several, test_first_one, test_fits_inside, test_at_the_start,
             test_at_the_end, test_touching, test_new_one_starts_earlier, test_in_between,
             test_covers_everything, test_exactly_the_same, test_touches_only_the_one_before,
             test_touches_only_the_one_after, test_one_point, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
