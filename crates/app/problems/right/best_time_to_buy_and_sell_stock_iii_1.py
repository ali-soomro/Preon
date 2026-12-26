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
    from functools import lru_cache
    @lru_cache(None)
    def go(i,left,hold):
        if i==len(prices) or left==0: return 0
        if hold: return max(go(i+1,left,True),go(i+1,left-1,False)+prices[i])
        return max(go(i+1,left,False),go(i+1,left,True)-prices[i])
    return go(0,2,False)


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
