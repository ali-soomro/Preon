# Tests for best_time_to_buy_and_sell_stock_iv.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from best_time_to_buy_and_sell_stock_iv import max_profit


def test_example():
    assert max_profit(2, [3, 2, 6, 5, 0, 3]) == 7


def test_once_is_enough():
    assert max_profit(2, [2, 4, 1]) == 2


def test_more_than_needed():
    assert max_profit(100, [1, 2, 1, 2, 1, 2]) == 3


def test_not_allowed_to_buy():
    assert max_profit(0, [1, 9]) == 0


def test_only_once():
    assert max_profit(1, [1, 5, 1, 6]) == 5


def test_better_to_wait_through_a_dip():
    assert max_profit(2, [1, 5, 4, 9, 2, 8]) == 14


def test_three_times():
    assert max_profit(3, [1, 5, 1, 6, 1, 9]) == 17


def test_one_day():
    assert max_profit(1, [5]) == 0


def test_twice_beats_once():
    assert max_profit(2, [1, 4, 2, 7]) == 8


def test_only_falling():
    assert max_profit(3, [9, 6, 4, 1]) == 0


def test_exactly_enough():
    assert max_profit(3, [1, 2, 1, 2, 1, 2]) == 3


def test_one_too_few():
    assert max_profit(2, [1, 2, 1, 4, 1, 3]) == 5


def test_once_through_everything():
    assert max_profit(1, [1, 5, 4, 9, 2, 8]) == 8


def test_never_changes():
    assert max_profit(2, [4, 4, 4]) == 0


def test_joining_two_rises():
    assert max_profit(2, [1, 5, 4, 9, 0, 3]) == 11


def test_random_1():
    assert max_profit(3, [2, 15, 9]) == 13


def test_random_2():
    assert max_profit(3, [4, 17, 9, 13]) == 17


def test_random_3():
    assert max_profit(2, [20, 11, 16, 6, 5, 11]) == 11


def test_random_4():
    assert max_profit(4, [7, 20, 8, 7, 3]) == 13


def test_random_5():
    assert max_profit(1, [15, 3, 10, 3, 4, 6, 14, 11]) == 11


def test_random_6():
    assert max_profit(1, [0, 18, 7, 6, 3, 3, 13, 7, 12]) == 18


def test_random_7():
    assert max_profit(1, [2, 14, 7, 7, 20, 0, 13, 4]) == 18


def test_random_8():
    assert max_profit(1, [6, 1, 3, 0, 20, 3, 18, 15, 12]) == 20


def test_random_9():
    assert max_profit(4, [1, 7, 17, 10]) == 16


def test_random_10():
    assert max_profit(2, [1, 15, 7, 8, 2, 0, 3, 20]) == 34


def test_random_11():
    assert max_profit(4, [5, 4, 19, 1, 17, 13, 1, 1, 2, 18]) == 48


def test_random_12():
    assert max_profit(1, [9, 9, 8, 4, 16, 12]) == 12


def test_random_13():
    assert max_profit(2, [9, 20, 3, 0]) == 11


def test_random_14():
    assert max_profit(2, [17, 20, 16, 8, 3, 3, 20, 15, 18, 3, 7]) == 21


def test_random_15():
    assert max_profit(3, [13, 7, 20, 8, 11, 14, 3, 15, 11]) == 31


def test_random_16():
    assert max_profit(2, [8, 2, 19, 13, 4, 17, 8]) == 30


def test_random_17():
    assert max_profit(4, [5, 2, 11, 1, 7, 19, 4, 16, 15, 6, 13]) == 46


def test_random_18():
    assert max_profit(1, [1, 11, 2]) == 10


def test_random_19():
    assert max_profit(2, [18, 4, 19, 16, 20, 4]) == 19


def test_random_20():
    assert max_profit(1, [18, 15, 1, 13, 17, 16, 3, 1, 6]) == 16


def test_random_21():
    assert max_profit(2, [7, 3, 11, 4, 8, 11, 17, 4]) == 21


def test_random_22():
    assert max_profit(3, [4, 3, 1, 7, 16, 5, 14]) == 24


def test_random_23():
    assert max_profit(4, [9, 10, 12, 18, 10]) == 9


def test_random_24():
    assert max_profit(1, [3, 9, 11]) == 8


def test_random_25():
    assert max_profit(4, [20, 11, 12, 2, 20, 19, 2, 11, 10, 12, 20]) == 38


def test_every_call_starts_fresh():
    tests = [test_example, test_once_is_enough, test_more_than_needed, test_not_allowed_to_buy,
             test_only_once, test_better_to_wait_through_a_dip, test_three_times, test_one_day,
             test_twice_beats_once, test_only_falling, test_exactly_enough, test_one_too_few,
             test_once_through_everything, test_never_changes, test_joining_two_rises, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
