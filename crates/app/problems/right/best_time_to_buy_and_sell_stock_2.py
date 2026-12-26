# Best Time to Buy and Sell Stock
#
# Each number is a share's price on one day. Buy on one day and sell on a later day.
# Return the biggest profit you can make, or 0 if you can't make any. It must be quick
# for long lists too.
#
# [7, 1, 5, 3, 6, 4] -> 5, buying at 1 and selling at 6
#
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock
# Press Cmd+B to run the tests.


def max_profit(prices):
    l, r, best = 0, 1, 0
    while r < len(prices):
        if prices[l] < prices[r]:
            best = max(best, prices[r] - prices[l])
        else:
            l = r
        r += 1
    return best


# ---- Tests ----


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
