# Coin Change
#
# You have as many of each coin as you like. Return the smallest number of coins that
# make exactly the amount, or -1 if it can't be done. It must be quick for big amounts
# too.
#
# [1, 2, 5] and 11 -> 3, from 5 + 5 + 1
#
# https://leetcode.com/problems/coin-change
# Press Cmd+B to run the tests, which are in tests/test_coin_change.py.


def coin_change(coins, amount):
    def go(left):
        if left == 0: return 0
        return min((go(left - c) + 1 for c in coins if c <= left), default=float("inf"))
    found = go(amount)
    return found if found < float("inf") else -1
