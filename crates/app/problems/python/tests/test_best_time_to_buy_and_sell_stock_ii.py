# Tests for best_time_to_buy_and_sell_stock_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from best_time_to_buy_and_sell_stock_ii import max_profit


def test_example():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 7


def test_only_rising():
    assert max_profit([1, 2, 3, 4, 5]) == 4


def test_only_falling():
    assert max_profit([7, 6, 4, 3, 1]) == 0


def test_one_day():
    assert max_profit([5]) == 0


def test_never_changes():
    assert max_profit([3, 3, 3]) == 0


def test_up_and_down():
    assert max_profit([1, 9, 1, 9]) == 16


def test_flat_in_the_middle():
    assert max_profit([2, 5, 5, 8]) == 6


def test_two_days():
    assert max_profit([3, 8]) == 5


def test_two_falling_days():
    assert max_profit([8, 3]) == 0


def test_falls_and_then_rises():
    assert max_profit([5, 3, 1, 4, 6]) == 5


def test_small_dips():
    assert max_profit([1, 4, 3, 6, 5, 9]) == 10


def test_free_shares():
    assert max_profit([0, 5, 0, 5]) == 10


def test_many_days():
    assert max_profit([1, 2, 4, 2, 5, 7, 2, 4, 9, 0]) == 15


def test_random_1():
    assert max_profit([3, 6, 11, 16, 13]) == 13


def test_random_2():
    assert max_profit([8, 15, 8, 1, 11, 6, 15]) == 26


def test_random_3():
    assert max_profit([5, 14, 1, 12, 10, 10]) == 20


def test_random_4():
    assert max_profit([8, 0, 8, 10]) == 10


def test_random_5():
    assert max_profit([12, 5]) == 0


def test_random_6():
    assert max_profit([14, 4, 15, 12]) == 11


def test_random_7():
    assert max_profit([7, 10, 11, 12, 4, 18, 17]) == 19


def test_random_8():
    assert max_profit([11, 11, 6, 1, 8, 16]) == 15


def test_random_9():
    assert max_profit([10, 14, 10, 11, 11, 10, 4, 13, 8]) == 14


def test_random_10():
    assert max_profit([13, 11, 1, 4, 12, 3, 17]) == 25


def test_random_11():
    assert max_profit([12, 11, 4]) == 0


def test_random_12():
    assert max_profit([5, 17]) == 12


def test_random_13():
    assert max_profit([12, 10, 12]) == 2


def test_random_14():
    assert max_profit([14, 3, 11]) == 8


def test_random_15():
    assert max_profit([13, 19, 7]) == 6


def test_random_16():
    assert max_profit([4, 18, 1, 19, 10, 11, 8]) == 33


def test_random_17():
    assert max_profit([7, 17, 16, 4, 16, 3, 15]) == 34


def test_random_18():
    assert max_profit([20, 16, 13, 7, 5]) == 0


def test_random_19():
    assert max_profit([13, 18]) == 5


def test_random_20():
    assert max_profit([4, 9, 11]) == 7


def test_random_21():
    assert max_profit([9, 9, 16, 18, 17]) == 9


def test_random_22():
    assert max_profit([17, 8, 17, 2, 9, 19, 4, 0]) == 26


def test_random_23():
    assert max_profit([9, 20, 12, 6, 10, 13, 16, 7, 13]) == 27


def test_random_24():
    assert max_profit([11, 5, 4, 15, 11]) == 11


def test_random_25():
    assert max_profit([3, 11, 2, 12, 13, 14, 17]) == 23


def test_every_call_starts_fresh():
    tests = [test_example, test_only_rising, test_only_falling, test_one_day, test_never_changes,
             test_up_and_down, test_flat_in_the_middle, test_two_days, test_two_falling_days,
             test_falls_and_then_rises, test_small_dips, test_free_shares, test_many_days,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
