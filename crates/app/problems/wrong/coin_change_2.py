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
    coins = sorted(coins, reverse=True)
    def go(i, left):
        if left == 0:
            return 0
        if i == len(coins):
            return -1
        for n in range(left // coins[i], -1, -1):
            rest = go(i + 1, left - n * coins[i])
            if rest >= 0:
                return n + rest
        return -1
    return go(0, amount)
