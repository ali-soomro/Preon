# Best Time to Buy and Sell Stock IV
#
# Each number is a share's price on one day. You can buy and sell at most k times, and
# must sell each share before you buy the next. Return the biggest total profit, or 0
# if there's none.
#
# k = 2 and [3, 2, 6, 5, 0, 3] -> 7, from 2 to 6 and from 0 to 3
#
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv
# Press Cmd+B to run the tests.


def max_profit(k, prices):
    buy, sell = [float("-inf")] * (k + 1), [0] * (k + 1)
    for p in prices:
        for i in range(1, k + 1): buy[i] = max(buy[i], sell[i - 1] - p); sell[i] = max(sell[i], buy[i] + p)
    return sell[k]


# ---- Tests ----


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
