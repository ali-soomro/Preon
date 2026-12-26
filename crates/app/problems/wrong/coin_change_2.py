# Coin Change
#
# You have as many of each coin as you like. Return the smallest number of coins that
# make exactly the amount, or -1 if it can't be done. It must be quick for big amounts
# too.
#
# [1, 2, 5] and 11 -> 3, from 5 + 5 + 1
#
# https://leetcode.com/problems/coin-change
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    assert coin_change([1, 2, 5], 11) == 3


def test_impossible():
    assert coin_change([2], 3) == -1


def test_nothing_to_pay():
    assert coin_change([1], 0) == 0


def test_biggest_first_is_wrong():
    assert coin_change([1, 3, 4], 6) == 2


def test_not_in_order():
    assert coin_change([5, 2], 9) == 3


def test_large_amount():
    assert coin_change([186, 419, 83, 408], 6_249) == 20


def test_coin_is_too_big():
    assert coin_change([9], 7) == -1
