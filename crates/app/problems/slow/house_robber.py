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
    def best(i): return 0 if i >= len(houses) else max(best(i + 1), houses[i] + best(i + 2))
    return best(0)
