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
    seen, now, count = {0}, [0], 0
    while now:
        if amount in now:
            return count
        nxt = []
        for a in now:
            for c in coins:
                if a + c <= amount and a + c not in seen:
                    seen.add(a + c)
                    nxt.append(a + c)
        now = nxt
        count += 1
    return -1
