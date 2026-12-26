# House Robber
#
# Each number is the money in one house along a street. You can't take from two houses
# next to each other, because that sets off the alarm. Return the most you can take.
#
# [1, 2, 3, 1] -> 4, from the first and the third
#
# https://leetcode.com/problems/house-robber
# Press Cmd+B to run the tests.


def best_loot(h):
    taken=set(); t=0
    for i in sorted(range(len(h)),key=lambda i:-h[i]):
        if i-1 not in taken and i+1 not in taken: taken.add(i); t+=h[i]
    return t


# ---- Tests ----


def test_example():
    assert best_loot([1, 2, 3, 1]) == 4


def test_five_houses():
    assert best_loot([2, 7, 9, 3, 1]) == 12


def test_one_house():
    assert best_loot([5]) == 5


def test_two_houses():
    assert best_loot([2, 1]) == 2


def test_two_in_between():
    assert best_loot([2, 1, 1, 2]) == 4


def test_nothing_there():
    assert best_loot([0, 0]) == 0


def test_long_street():
    assert best_loot([1] * 60) == 30


def test_the_richest_isnt_best():
    assert best_loot([4, 5, 4]) == 8
