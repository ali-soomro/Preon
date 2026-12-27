# Tests for largest_rectangle_in_histogram.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from largest_rectangle_in_histogram import largest


def test_example():
    assert largest([2, 1, 5, 6, 2, 3]) == 10


def test_two_bars():
    assert largest([2, 4]) == 4


def test_low_but_wide():
    assert largest([1, 1, 1, 1, 3]) == 5


def test_one_bar():
    assert largest([7]) == 7


def test_with_a_gap():
    assert largest([5, 0, 5]) == 5


def test_rising():
    assert largest([1, 2, 3, 4, 5]) == 9


def test_long_row():
    assert largest(list(range(1, 40_001))) == 400_020_000


def test_low_in_the_middle():
    assert largest([2, 1, 2]) == 3


def test_falling():
    assert largest([5, 4, 3, 2, 1]) == 9


def test_all_equal():
    assert largest([3, 3, 3, 3]) == 12


def test_a_hill():
    assert largest([1, 3, 5, 3, 1]) == 9


def test_a_dip_in_the_middle():
    assert largest([6, 6, 2, 6, 6]) == 12


def test_wide_across_a_dip():
    assert largest([4, 4, 3, 4, 4]) == 15


def test_only_flat_ground():
    assert largest([0, 0, 1]) == 1


def test_random_1():
    assert largest([0, 4, 7, 3, 0, 7, 10, 4, 6, 5]) == 20


def test_random_2():
    assert largest([8, 6, 3, 5, 5, 2, 4, 2]) == 16


def test_random_3():
    assert largest([2, 2, 4, 10, 10, 9, 9, 12]) == 45


def test_random_4():
    assert largest([10, 1, 0, 1, 9, 2]) == 10


def test_random_5():
    assert largest([0, 11, 1, 6, 5, 5, 2, 10]) == 15


def test_random_6():
    assert largest([1, 10, 2, 10, 6, 9]) == 18


def test_random_7():
    assert largest([9, 1, 8]) == 9


def test_random_8():
    assert largest([6, 12, 11, 9, 6, 11, 11, 9, 9, 5]) == 54


def test_random_9():
    assert largest([7, 1, 1, 9, 7, 1, 2, 6, 9]) == 14


def test_random_10():
    assert largest([9, 12, 7, 5, 10, 10, 12, 1, 6]) == 35


def test_random_11():
    assert largest([6, 2, 11, 8, 10, 0, 6, 12, 10, 11, 0]) == 30


def test_random_12():
    assert largest([3, 2, 3, 12, 0, 7, 7, 1, 11]) == 14


def test_random_13():
    assert largest([0, 9, 9, 1, 6, 12]) == 18


def test_random_14():
    assert largest([10, 10, 2, 8, 5, 3, 11, 3, 3]) == 20


def test_random_15():
    assert largest([6, 1, 5]) == 6


def test_random_16():
    assert largest([0, 10, 10, 0, 3, 8, 8, 3, 5]) == 20


def test_random_17():
    assert largest([4, 0, 2, 11, 3, 4, 9]) == 12


def test_random_18():
    assert largest([8, 11, 1, 7]) == 16


def test_random_19():
    assert largest([3, 7, 7, 2, 6, 6]) == 14


def test_random_20():
    assert largest([10, 8]) == 16


def test_random_21():
    assert largest([1, 0, 4, 11, 11, 10, 1, 1, 8, 5]) == 30


def test_random_22():
    assert largest([5, 4, 11, 2, 11, 0, 12, 1, 0, 10]) == 12


def test_random_23():
    assert largest([10, 3, 8, 6]) == 12


def test_random_24():
    assert largest([6, 0, 12, 12, 12, 11, 6, 3]) == 44


def test_random_25():
    assert largest([11, 11, 7, 8, 2, 7, 2, 8, 1, 4, 6]) == 28


def test_every_call_starts_fresh():
    tests = [test_example, test_two_bars, test_low_but_wide, test_one_bar, test_with_a_gap, test_rising,
             test_low_in_the_middle, test_falling, test_all_equal, test_a_hill,
             test_a_dip_in_the_middle, test_wide_across_a_dip, test_only_flat_ground, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
