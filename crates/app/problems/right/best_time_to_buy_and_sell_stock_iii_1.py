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


def max_profit(prices):
    from functools import lru_cache
    @lru_cache(None)
    def go(i,left,hold):
        if i==len(prices) or left==0: return 0
        if hold: return max(go(i+1,left,True),go(i+1,left-1,False)+prices[i])
        return max(go(i+1,left,False),go(i+1,left,True)-prices[i])
    return go(0,2,False)
