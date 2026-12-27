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
    buy, sell = [float("-inf")] * (k + 1), [0] * (k + 1)
    for p in prices:
        for i in range(1, k + 1): buy[i] = max(buy[i], sell[i - 1] - p); sell[i] = max(sell[i], buy[i] + p)
    return sell[k]
