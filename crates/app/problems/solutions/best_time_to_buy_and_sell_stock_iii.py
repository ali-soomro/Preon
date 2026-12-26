# Best Time to Buy and Sell Stock III
#
# Each number is a share's price on one day. You can buy and sell at most twice, and
# must sell the first share before you buy the second. Return the biggest total
# profit, or 0 if there's none.
#
# [3, 3, 5, 0, 0, 3, 1, 4] -> 6, from 0 to 3 and from 1 to 4
#
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii
# Press Cmd+B to run the tests.


def max_profit(prices):
    buy1 = buy2 = float("-inf"); sell1 = sell2 = 0
    for p in prices: buy1 = max(buy1, -p); sell1 = max(sell1, buy1 + p); buy2 = max(buy2, sell1 - p); sell2 = max(sell2, buy2 + p)
    return sell2


# ---- Tests ----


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
