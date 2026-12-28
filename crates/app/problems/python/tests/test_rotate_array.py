# Tests for rotate_array.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from rotate_array import rotate


def after(numbers, k):
    rotate(numbers, k)
    return numbers


def test_example():
    assert after([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]


def test_half_way():
    assert after([-1, -100, 3, 99], 2) == [3, 99, -1, -100]


def test_more_than_the_length():
    assert after([1, 2, 3], 4) == [3, 1, 2]


def test_two_numbers():
    assert after([1, 2], 1) == [2, 1]


def test_full_circle():
    assert after([1, 2, 3], 5) == [2, 3, 1]
    assert after([1, 2, 3], 3) == [1, 2, 3]
    assert after([1, 2, 3], 0) == [1, 2, 3]


def test_long_list():
    assert after(list(range(60_000)), 30_000) == list(range(30_000, 60_000)) + list(range(30_000))


def test_by_one():
    assert after([1, 2, 3, 4], 1) == [4, 1, 2, 3]


def test_all_but_one():
    assert after([1, 2, 3, 4], 3) == [2, 3, 4, 1]


def test_many_times_round():
    assert after([1, 2, 3], 100) == [3, 1, 2]


def test_equal_numbers():
    assert after([1, 1, 2], 1) == [2, 1, 1]


def test_big_k():
    assert after([1, 2], 1_000_001) == [2, 1]


def test_random_1():
    assert after([-3, 19, -2, -7, 21], 4) == [19, -2, -7, 21, -3]


def test_random_2():
    assert after([11, -6, 15, -18, 16], 4) == [-6, 15, -18, 16, 11]


def test_random_3():
    assert after([8, 6, 9, 0, 17], 8) == [9, 0, 17, 8, 6]


def test_random_4():
    assert after([13, 6, 16, 15, 30, 29, 8, 9], 3) == [29, 8, 9, 13, 6, 16, 15, 30]


def test_random_5():
    assert after([-4, -14, 1, 11, 28, 15, 14, -13], 7) == [-14, 1, 11, 28, 15, 14, -13, -4]


def test_random_6():
    assert after([-6, 2, -20, -13, 7, 18, -19, 26], 6) == [-20, -13, 7, 18, -19, 26, -6, 2]


def test_random_7():
    assert after([-2, -13, 7, -17, 10, 18], 1) == [18, -2, -13, 7, -17, 10]


def test_random_8():
    assert after([30, 7, -13, 8, -6, 3, -8], 9) == [3, -8, 30, 7, -13, 8, -6]


def test_random_9():
    assert after([-1, 15, 16, -15, -20, -3, 11, 28], 7) == [15, 16, -15, -20, -3, 11, 28, -1]


def test_random_10():
    assert after([22, 30, -2, -15, -6, 13, -5], 12) == [-2, -15, -6, 13, -5, 22, 30]


def test_random_11():
    assert after([-18, 11, 19], 11) == [11, 19, -18]


def test_random_12():
    assert after([11, -17], 1) == [-17, 11]


def test_random_13():
    assert after([0, 30, 15, 27, -17], 11) == [-17, 0, 30, 15, 27]


def test_random_14():
    assert after([-7, 4, 3], 7) == [3, -7, 4]


def test_random_15():
    assert after([7, 0, 19, -9, 17, -1, 10], 8) == [10, 7, 0, 19, -9, 17, -1]


def test_random_16():
    assert after([28, 21, -18, -9, 26, -17], 2) == [26, -17, 28, 21, -18, -9]


def test_random_17():
    assert after([11, -20, -4, 15], 11) == [-20, -4, 15, 11]


def test_random_18():
    assert after([8, 23, 9], 5) == [23, 9, 8]


def test_random_19():
    assert after([-19, 22, 19, 7, 6], 7) == [7, 6, -19, 22, 19]


def test_random_20():
    assert after([0, 9, 8, -13, 6, 25, 14, 3], 4) == [6, 25, 14, 3, 0, 9, 8, -13]


def test_random_21():
    assert after([18, 13], 3) == [13, 18]


def test_random_22():
    assert after([27, 25, 30, 14, 21, -1, -7], 12) == [30, 14, 21, -1, -7, 27, 25]


def test_random_23():
    assert after([25, -19, -7, 9], 3) == [-19, -7, 9, 25]


def test_random_24():
    assert after([-16, -3, 5, 25], 6) == [5, 25, -16, -3]


def test_random_25():
    assert after([-18, 19, 4], 4) == [4, -18, 19]


def test_every_call_starts_fresh():
    tests = [test_example, test_half_way, test_more_than_the_length, test_two_numbers, test_full_circle,
             test_by_one, test_all_but_one, test_many_times_round, test_equal_numbers, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
