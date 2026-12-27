# Best Time to Buy and Sell Stock II
#
# Each number is a share's price on one day. You can buy and sell as often as you
# like, but hold only one share at a time. You may sell and buy again on the same day.
# Return the biggest total profit.
#
# [7, 1, 5, 3, 6, 4] -> 7, from buying at 1 and 3, and selling at 5 and 6
#
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii
# Press Cmd+B to run the tests, which are in tests/test_best_time_to_buy_and_sell_stock_ii.py.


def max_profit(prices):
    best, low = 0, prices[0]
    for p in prices: low = min(low, p); best = max(best, p - low)
    return best
