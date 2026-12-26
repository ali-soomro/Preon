# Best Time to Buy and Sell Stock II
#
# Each number is a share's price on one day. You can buy and sell as often as you
# like, but hold only one share at a time. You may sell and buy again on the same day.
# Return the biggest total profit.
#
# [7, 1, 5, 3, 6, 4] -> 7, from buying at 1 and 3, and selling at 5 and 6
#
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii
# Press Cmd+B to run the tests.


def max_profit(prices):
    best, low = 0, prices[0]
    for p in prices: low = min(low, p); best = max(best, p - low)
    return best


# ---- Tests ----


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
