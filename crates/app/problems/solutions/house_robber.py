# House Robber
#
# Each number is the money in one house along a street. You can't take from two houses
# next to each other, because that sets off the alarm. Return the most you can take.
#
# [1, 2, 3, 1] -> 4, from the first and the third
#
# https://leetcode.com/problems/house-robber
# Press Cmd+B to run the tests, which are in tests/test_house_robber.py.


def best_loot(houses):
    a = b = 0
    for n in houses: a, b = b, max(b, a + n)
    return b
