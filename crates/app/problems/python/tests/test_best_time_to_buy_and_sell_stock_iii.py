# Tests for best_time_to_buy_and_sell_stock_iii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from best_time_to_buy_and_sell_stock_iii import max_profit


def test_example():
    assert max_profit([3, 3, 5, 0, 0, 3, 1, 4]) == 6


def test_once_is_enough():
    assert max_profit([1, 2, 3, 4, 5]) == 4


def test_only_falling():
    assert max_profit([7, 6, 4, 3, 1]) == 0


def test_one_day():
    assert max_profit([1]) == 0


def test_the_best_two_of_three():
    assert max_profit([1, 5, 1, 6, 1, 9]) == 13


def test_better_to_wait_through_a_dip():
    assert max_profit([1, 5, 4, 9, 2, 8]) == 14


def test_twice_beats_once():
    assert max_profit([1, 4, 2, 7]) == 8


def test_many_days():
    assert max_profit(list(range(4_000))) == 3_999


def test_two_days():
    assert max_profit([2, 9]) == 7


def test_two_falling_days():
    assert max_profit([9, 2]) == 0


def test_never_changes():
    assert max_profit([4, 4, 4]) == 0


def test_three_equal_rises():
    assert max_profit([1, 3, 1, 3, 1, 3]) == 4


def test_one_rise_split_in_two():
    assert max_profit([1, 10, 9, 20]) == 20


def test_the_big_one_is_last():
    assert max_profit([5, 6, 1, 2, 0, 9]) == 10


def test_random_1():
    assert max_profit([3, 4, 0]) == 1


def test_random_2():
    assert max_profit([10, 2, 8]) == 6


def test_random_3():
    assert max_profit([4, 10, 9]) == 6


def test_random_4():
    assert max_profit([8, 13, 8, 19, 12, 5, 3, 0]) == 16


def test_random_5():
    assert max_profit([2, 11, 17, 9, 17, 3, 5, 7, 14, 9]) == 26


def test_random_6():
    assert max_profit([8, 4, 4, 2, 7, 11]) == 9


def test_random_7():
    assert max_profit([6, 10, 10, 17, 11, 4, 14, 9]) == 21


def test_random_8():
    assert max_profit([6, 19, 5, 4, 9, 1, 17, 13, 8]) == 29


def test_random_9():
    assert max_profit([13, 13, 1, 4, 4, 4, 9, 19, 20, 15]) == 19


def test_random_10():
    assert max_profit([14, 14, 13, 16]) == 3


def test_random_11():
    assert max_profit([12, 16, 0, 5, 1, 2]) == 9


def test_random_12():
    assert max_profit([20, 19, 12, 20, 20, 3, 1, 14, 15]) == 22


def test_random_13():
    assert max_profit([10, 6, 15]) == 9


def test_random_14():
    assert max_profit([9, 17, 8]) == 8


def test_random_15():
    assert max_profit([20, 9, 13, 1, 6, 8]) == 11


def test_random_16():
    assert max_profit([19, 1, 18, 1, 8]) == 24


def test_random_17():
    assert max_profit([13, 18, 18, 13, 6, 10, 13, 16, 20]) == 19


def test_random_18():
    assert max_profit([18, 12, 0, 11, 9, 11, 15, 16]) == 18


def test_random_19():
    assert max_profit([11, 4, 13, 11, 19, 0, 15, 8, 20]) == 35


def test_random_20():
    assert max_profit([8, 6, 14, 17, 13, 18, 17, 12]) == 16


def test_random_21():
    assert max_profit([18, 14, 9, 3, 9]) == 6


def test_random_22():
    assert max_profit([10, 16, 3, 15, 13, 0, 3, 4]) == 18


def test_random_23():
    assert max_profit([7, 6, 1, 12, 2, 19, 5, 14, 7, 18]) == 31


def test_random_24():
    assert max_profit([14, 20, 9, 13, 20, 15]) == 17


def test_random_25():
    assert max_profit([18, 6, 10, 5, 13, 15, 3, 5, 6]) == 14


def test_every_call_starts_fresh():
    tests = [test_example, test_once_is_enough, test_only_falling, test_one_day,
             test_the_best_two_of_three, test_better_to_wait_through_a_dip, test_twice_beats_once,
             test_two_days, test_two_falling_days, test_never_changes, test_three_equal_rises,
             test_one_rise_split_in_two, test_the_big_one_is_last, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
