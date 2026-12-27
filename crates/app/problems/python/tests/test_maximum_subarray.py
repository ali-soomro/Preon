# Tests for maximum_subarray.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from maximum_subarray import max_sum


def test_example():
    assert max_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_one_number():
    assert max_sum([1]) == 1


def test_all_of_them():
    assert max_sum([5, 4, -1, 7, 8]) == 23


def test_only_negative():
    assert max_sum([-3, -1, -2]) == -1


def test_two_groups():
    assert max_sum([8, -20, 5, 5]) == 10


def test_long_list():
    assert max_sum([1, -2] * 30_000 + [3, 4]) == 7


def test_one_negative_number():
    assert max_sum([-4]) == -4


def test_only_zeros():
    assert max_sum([0, 0]) == 0


def test_through_a_small_dip():
    assert max_sum([4, -1, 5]) == 8


def test_at_the_start():
    assert max_sum([6, 2, -9, 3]) == 8


def test_zero_beats_negative():
    assert max_sum([-2, 0, -1]) == 0


def test_random_1():
    assert max_sum([8, 3, 5, 2, -8, -3, 4, -6, 1, 0]) == 18


def test_random_2():
    assert max_sum([1, 3, -9]) == 4


def test_random_3():
    assert max_sum([-7, 6, 8, 2, -4, -10, 8]) == 16


def test_random_4():
    assert max_sum([-4, -5, -10, 5]) == 5


def test_random_5():
    assert max_sum([4, -8, -11, -11, 6, -3, 5, -7, -6]) == 8


def test_random_6():
    assert max_sum([-5, -3, 4, 7, -4, 7, -4, -10, -11]) == 14


def test_random_7():
    assert max_sum([9, 0]) == 9


def test_random_8():
    assert max_sum([-11, 1, -5, 5, -11]) == 5


def test_random_9():
    assert max_sum([-9, -2, 0, -7, 7, 4, -5, -7, 3, 5]) == 11


def test_random_10():
    assert max_sum([0, -2, -5, -1, -4, -9, -8]) == 0


def test_random_11():
    assert max_sum([4, -3, -3, 0, 7, 0, -12, -11, 2, -9]) == 7


def test_random_12():
    assert max_sum([-8, 9, 9]) == 18


def test_random_13():
    assert max_sum([7, -2, 2, -7, -4, 1, -10]) == 7


def test_random_14():
    assert max_sum([8, -10, 7]) == 8


def test_random_15():
    assert max_sum([-2, -10, 6, -5, -2, -12, -9, -4, 2, 7]) == 9


def test_random_16():
    assert max_sum([-11, 8, -1, 7, 9, -6]) == 23


def test_random_17():
    assert max_sum([-2, -1]) == -1


def test_random_18():
    assert max_sum([-2, 5, -1, 2, 5, -7, 1, -8, -11, 7]) == 11


def test_random_19():
    assert max_sum([6, 2]) == 8


def test_random_20():
    assert max_sum([4, -10, 2, -3, -1, -2, 3, -9, 6, 8]) == 14


def test_random_21():
    assert max_sum([-3, 7, 5, -9, -10, -2, -9, -1, 1, -4]) == 12


def test_random_22():
    assert max_sum([2, -4, -11, -8, 6, -10, 1]) == 6


def test_random_23():
    assert max_sum([0, 6, -7, 5, 6]) == 11


def test_random_24():
    assert max_sum([-2, 1]) == 1


def test_random_25():
    assert max_sum([-12, 7, 8, -8, 2, -2, -2, 3, -5]) == 15


def test_every_call_starts_fresh():
    tests = [test_example, test_one_number, test_all_of_them, test_only_negative, test_two_groups,
             test_one_negative_number, test_only_zeros, test_through_a_small_dip, test_at_the_start,
             test_zero_beats_negative, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
