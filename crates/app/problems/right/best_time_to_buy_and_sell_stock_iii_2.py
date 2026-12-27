# Best Time to Buy and Sell Stock III
#
# Each number is a share's price on one day. You can buy and sell at most twice, and
# must sell the first share before you buy the second. Return the biggest total
# profit, or 0 if there's none.
#
# [3, 3, 5, 0, 0, 3, 1, 4] -> 6, from 0 to 3 and from 1 to 4
#
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii
# Press Cmd+B to run the tests, which are in tests/test_best_time_to_buy_and_sell_stock_iii.py.


def max_profit(p):
    def one(a):
        m=float('inf'); b=0
        for x in a: m=min(m,x); b=max(b,x-m)
        return b
    return max(one(p[:i])+one(p[i:]) for i in range(len(p)))
