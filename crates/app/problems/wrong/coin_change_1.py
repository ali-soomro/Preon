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
    if amount == 0:
        return 0
    coins, best = sorted(coins, reverse=True), None
    for i in range(len(coins)):
        left, count = amount, 0
        for c in coins[i:]:
            count += left // c
            left %= c
        if left == 0 and (best is None or count < best):
            best = count
    return -1 if best is None else best
