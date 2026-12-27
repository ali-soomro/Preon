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


def max_profit(k,prices):
    def best(lo,hi):
        r=(0,0,0); m=lo
        for i in range(lo,hi):
            if prices[i]<=prices[m]: m=i
            if prices[i]-prices[m]>r[0]: r=(prices[i]-prices[m],m,i)
        return r
    segs=[(0,len(prices))]; tot=0
    for _ in range(k):
        c=[(best(*s),s) for s in segs]
        if not c: break
        (p,i,j),s=max(c)
        if p==0: break
        tot+=p; segs.remove(s); segs+=[(s[0],i),(j+1,s[1])]
        segs=[s for s in segs if s[0]<s[1]]
    return tot
