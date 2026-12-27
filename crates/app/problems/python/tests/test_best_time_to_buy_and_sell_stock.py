# Tests for best_time_to_buy_and_sell_stock.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from best_time_to_buy_and_sell_stock import max_profit


def test_example():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5


def test_only_falling():
    assert max_profit([7, 6, 4, 3, 1]) == 0


def test_lowest_comes_last():
    assert max_profit([3, 8, 1]) == 5


def test_one_day():
    assert max_profit([5]) == 0


def test_best_after_new_low():
    assert max_profit([4, 6, 1, 2, 9]) == 8


def test_many_days():
    assert max_profit(list(range(60_000, 0, -1)) + [50_000]) == 49_999


def test_neither_the_lowest_nor_the_highest():
    assert max_profit([9, 3, 8, 1, 2]) == 5


def test_only_rising():
    assert max_profit([1, 2, 3, 4]) == 3


def test_never_changes():
    assert max_profit([7, 7, 7]) == 0


def test_two_days():
    assert max_profit([2, 9]) == 7


def test_two_falling_days():
    assert max_profit([9, 2]) == 0


def test_best_before_the_low():
    assert max_profit([2, 10, 1, 4]) == 8


def test_random_1():
    assert max_profit([31, 54, 6, 46]) == 40


def test_random_2():
    assert max_profit([4, 43, 0, 11, 31, 40, 42, 4, 18, 32]) == 42


def test_random_3():
    assert max_profit([36, 56, 16, 38, 17, 12, 7, 47, 34, 16]) == 40


def test_random_4():
    assert max_profit([24, 59, 13]) == 35


def test_random_5():
    assert max_profit([17, 34, 45, 52, 25, 26, 3, 34, 40]) == 37


def test_random_6():
    assert max_profit([14, 44, 49, 2, 18, 9, 34, 49]) == 47


def test_random_7():
    assert max_profit([38, 12, 45, 2, 23, 22, 57, 42, 49, 2]) == 55


def test_random_8():
    assert max_profit([37, 36, 28, 57, 38, 8, 0]) == 29


def test_random_9():
    assert max_profit([55, 45, 42]) == 0


def test_random_10():
    assert max_profit([52, 23, 49, 17]) == 26


def test_random_11():
    assert max_profit([42, 1, 21, 28, 50, 5]) == 49


def test_random_12():
    assert max_profit([56, 32, 26]) == 0


def test_random_13():
    assert max_profit([11, 1, 55, 26, 39, 58]) == 57


def test_random_14():
    assert max_profit([43, 12, 48, 43, 49, 60, 15, 10, 58, 26]) == 48


def test_random_15():
    assert max_profit([19, 52, 39, 49, 40, 17]) == 33


def test_random_16():
    assert max_profit([48, 19, 46, 27, 54]) == 35


def test_random_17():
    assert max_profit([16, 34, 47]) == 31


def test_random_18():
    assert max_profit([45, 49, 26, 45, 23, 38, 33, 41]) == 19


def test_random_19():
    assert max_profit([18, 15, 54, 53, 52]) == 39


def test_random_20():
    assert max_profit([28, 37, 28, 52, 59, 25, 57]) == 32


def test_random_21():
    assert max_profit([42, 56, 7, 34]) == 27


def test_random_22():
    assert max_profit([59, 1, 43, 24, 60, 18, 31]) == 59


def test_random_23():
    assert max_profit([59, 8, 19, 54, 45, 38, 4]) == 46


def test_random_24():
    assert max_profit([53, 3, 27, 57, 52, 35, 38, 47, 0]) == 54


def test_random_25():
    assert max_profit([22, 53, 53, 29, 41]) == 31


def test_every_call_starts_fresh():
    tests = [test_example, test_only_falling, test_lowest_comes_last, test_one_day,
             test_best_after_new_low, test_neither_the_lowest_nor_the_highest, test_only_rising,
             test_never_changes, test_two_days, test_two_falling_days, test_best_before_the_low,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
