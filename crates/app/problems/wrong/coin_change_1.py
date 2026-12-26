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
