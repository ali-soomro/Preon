# Tests for longest_increasing_subsequence.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from longest_increasing_subsequence import longest_rise


def test_example():
    assert longest_rise([10, 9, 2, 5, 3, 7, 101, 18]) == 4


def test_with_repeats():
    assert longest_rise([0, 1, 0, 3, 2, 3]) == 4


def test_all_equal():
    assert longest_rise([7, 7, 7]) == 1


def test_falling():
    assert longest_rise([3, 2, 1]) == 1


def test_one_number():
    assert longest_rise([4]) == 1


def test_a_big_start_isnt_best():
    assert longest_rise([4, 10, 4, 3, 8, 9]) == 3


def test_rising():
    assert longest_rise(list(range(500))) == 500


def test_best_one_ends_early():
    assert longest_rise([1, 2, 0]) == 2


def test_two_numbers():
    assert longest_rise([1, 2]) == 2


def test_negative_numbers():
    assert longest_rise([-3, -5, -2, -4, -1]) == 3


def test_best_one_starts_late():
    assert longest_rise([9, 8, 1, 2, 3]) == 3


def test_two_rises_mixed():
    assert longest_rise([10, 1, 11, 2, 12, 3, 4]) == 4


def test_a_repeat_in_the_middle():
    assert longest_rise([1, 2, 2, 3]) == 3


def test_smallest_possible_number():
    assert longest_rise([-2_147_483_648, 0, 2_147_483_647]) == 3


def test_random_1():
    assert longest_rise([9, 1, -8, -3, 12, -2, 10, 15, 11, -7]) == 5


def test_random_2():
    assert longest_rise([7, 17, -1, 17, 12, 15, 9, 9]) == 3


def test_random_3():
    assert longest_rise([11, 0, 18, 17, 17, 20, -9, 8, -5, 4, 17, 4]) == 4


def test_random_4():
    assert longest_rise([-6, -3, 15, 3, 12, -9, 20, -9, 14, 8, 19]) == 6


def test_random_5():
    assert longest_rise([16, -1, 19, 8]) == 2


def test_random_6():
    assert longest_rise([-6, 2, 19]) == 3


def test_random_7():
    assert longest_rise([0, 13, 5, -5, -2, 11, 16, 8]) == 4


def test_random_8():
    assert longest_rise([11, 8, -4, 0, -1, 15, 18]) == 4


def test_random_9():
    assert longest_rise([13, 5, -3, -1, 14, 11, -5, -7, 9]) == 3


def test_random_10():
    assert longest_rise([-2, 13, 20, 19, 11, 4, -4, 9]) == 3


def test_random_11():
    assert longest_rise([-7, 20, 17, 15, -1, 11, -3, 20, 16, 18, 17, -7]) == 5


def test_random_12():
    assert longest_rise([4, 6, -9, 11, 0]) == 3


def test_random_13():
    assert longest_rise([5, 17, 18, -4, 13, 18, 13, -7, 1, 5, 15]) == 4


def test_random_14():
    assert longest_rise([7, 15, 15, 5, -4, 0, 10, 5, 14]) == 4


def test_random_15():
    assert longest_rise([-9, -6, 7, 15, 2, 7, -1, 4, -8, 11]) == 5


def test_random_16():
    assert longest_rise([10, -3, 11]) == 2


def test_random_17():
    assert longest_rise([16, 1, 11, -8, 10]) == 2


def test_random_18():
    assert longest_rise([20, 13, 8, 14, 4, 14, -8, 6]) == 2


def test_random_19():
    assert longest_rise([16, 0, 7]) == 2


def test_random_20():
    assert longest_rise([-5, -3, 7, 3, 18, -7, 16, -7, 10, -3, 6, 10]) == 5


def test_random_21():
    assert longest_rise([-9, 0, 16, 14, 11, 3, 8, 19, -1, 6, 11]) == 5


def test_random_22():
    assert longest_rise([4, -2, -6]) == 1


def test_random_23():
    assert longest_rise([8, -9, 19, -2, 17, -4, -1, 1, 12, 18, 14, -2]) == 6


def test_random_24():
    assert longest_rise([15, 9, 9, 6, 0, -4]) == 1


def test_random_25():
    assert longest_rise([-2, 1, 0, -2, 12, 8, 7, 4, 17, 18, 7, 19]) == 6


def test_every_call_starts_fresh():
    tests = [test_example, test_with_repeats, test_all_equal, test_falling, test_one_number,
             test_a_big_start_isnt_best, test_best_one_ends_early, test_two_numbers,
             test_negative_numbers, test_best_one_starts_late, test_two_rises_mixed,
             test_a_repeat_in_the_middle, test_smallest_possible_number, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
