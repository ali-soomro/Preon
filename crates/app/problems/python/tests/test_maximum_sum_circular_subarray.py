# Tests for maximum_sum_circular_subarray.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from maximum_sum_circular_subarray import best_circle


def test_example():
    assert best_circle([5, -3, 5]) == 10


def test_no_need_to_go_round():
    assert best_circle([1, -2, 3, -2]) == 3


def test_all_negative():
    assert best_circle([-3, -2, -3]) == -2


def test_three_numbers_round_the_end():
    assert best_circle([3, -1, 2, -1]) == 4


def test_all_of_them():
    assert best_circle([1, 2, 3]) == 6


def test_one_number():
    assert best_circle([-5]) == -5


def test_in_the_middle():
    assert best_circle([-9, 4, 4, -9]) == 8


def test_long_circle():
    assert best_circle([1, -1] * 15_000) == 1


def test_across_the_smallest():
    assert best_circle([10, -5, 10, -4, -4]) == 15


def test_two_numbers():
    assert best_circle([3, -1]) == 3


def test_only_zeros():
    assert best_circle([0, 0, 0]) == 0


def test_zero_and_negative():
    assert best_circle([-2, 0, -3]) == 0


def test_nothing_twice():
    assert best_circle([4, -1, 4]) == 8


def test_only_the_ends():
    assert best_circle([6, -20, -20, 7]) == 13


def test_negative_ends():
    assert best_circle([-1, 5, 5, -1]) == 10


def test_random_1():
    assert best_circle([-3, -3, 6, -6, 0, -5, -2, -7, -2]) == 6


def test_random_2():
    assert best_circle([-4, -7, 2, -6, -8, 5, -10, -4, 6, 0]) == 6


def test_random_3():
    assert best_circle([-5, -3, -8, 8, 8, 0, 1, 9]) == 26


def test_random_4():
    assert best_circle([-2, 8, 0, 2, 2, 5]) == 17


def test_random_5():
    assert best_circle([-5, 9, 3, -2, -9, 6]) == 13


def test_random_6():
    assert best_circle([-4, 7]) == 7


def test_random_7():
    assert best_circle([-9, 5, -10, -9, -8, 5, 9]) == 14


def test_random_8():
    assert best_circle([-9, -9, -4, -4]) == -4


def test_random_9():
    assert best_circle([-5, -10, 7, 7, -7, 3, -8, -6, -2]) == 14


def test_random_10():
    assert best_circle([-2, -4]) == -2


def test_random_11():
    assert best_circle([-9, 5, 4, 3, -1, -8, 8]) == 12


def test_random_12():
    assert best_circle([0, -5]) == 0


def test_random_13():
    assert best_circle([5, -4, 9, 3, -2]) == 15


def test_random_14():
    assert best_circle([7, -7, 1, 3, 4, 9]) == 24


def test_random_15():
    assert best_circle([1, -9, 9]) == 10


def test_random_16():
    assert best_circle([5, -7, 5, -5, -2, 2, -2, 0, -1, 9]) == 14


def test_random_17():
    assert best_circle([-9, -7, 3, -3]) == 3


def test_random_18():
    assert best_circle([-3, -5, 8, -9, -6, 8]) == 8


def test_random_19():
    assert best_circle([-8, 2]) == 2


def test_random_20():
    assert best_circle([-2, 2, 6, -7, 3, 9, -1, -7]) == 13


def test_random_21():
    assert best_circle([1, 7, 5, -1, 3]) == 16


def test_random_22():
    assert best_circle([-1, 8, 4, -1, -3, 8, 7]) == 26


def test_random_23():
    assert best_circle([-6, 9]) == 9


def test_random_24():
    assert best_circle([0, 8, 1, -9, 7]) == 16


def test_random_25():
    assert best_circle([-7, 3, 7, -4]) == 10


def test_every_call_starts_fresh():
    tests = [test_example, test_no_need_to_go_round, test_all_negative,
             test_three_numbers_round_the_end, test_all_of_them, test_one_number, test_in_the_middle,
             test_across_the_smallest, test_two_numbers, test_only_zeros, test_zero_and_negative,
             test_nothing_twice, test_only_the_ends, test_negative_ends, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
