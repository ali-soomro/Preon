# Best Time to Buy and Sell Stock IV
#
# Each number is a share's price on one day. You can buy and sell at most k times, and
# must sell each share before you buy the next. Return the biggest total profit, or 0
# if there's none.
#
# k = 2 and [3, 2, 6, 5, 0, 3] -> 7, from 2 to 6 and from 0 to 3
#
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv
# Press Cmd+B to run the tests, which are in tests/test_best_time_to_buy_and_sell_stock_iv.py.


def max_profit(k, prices):
    rises, low = [], prices[0]
    for a, b in zip(prices, prices[1:] + [-1]):
        if b < a: rises.append(a - low); low = b
    return sum(sorted(rises, reverse=True)[:k])
