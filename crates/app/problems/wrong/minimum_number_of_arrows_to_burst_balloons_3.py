# Minimum Number of Arrows to Burst Balloons
#
# Each balloon covers the wall from its first number to its second, both included. An
# arrow shot straight up at any point bursts every balloon that covers that point.
# Return the smallest number of arrows that bursts them all.
#
# [[10, 16], [2, 8], [1, 6], [7, 12]] -> 2, for example at 6 and 11
#
# https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons
# Press Cmd+B to run the tests.


def fewest_arrows(b):
    b=list(map(tuple,b)); c=0
    while b:
        p=max((e for x in b for e in x),key=lambda p:sum(s<=p<=e for s,e in b))
        b=[x for x in b if not x[0]<=p<=x[1]]; c+=1
    return c


# ---- Tests ----


def test_example():
    assert fewest_arrows([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2


def test_all_apart():
    assert fewest_arrows([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4


def test_touching():
    assert fewest_arrows([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2


def test_one_balloon():
    assert fewest_arrows([[1, 2]]) == 1


def test_the_same_place():
    assert fewest_arrows([[1, 5], [1, 5]]) == 1


def test_two_inside_a_big_one():
    assert fewest_arrows([[1, 10], [2, 3], [4, 5]]) == 2


def test_negative_numbers():
    assert fewest_arrows([[-5, -1], [-3, 2], [1, 4]]) == 2


def test_the_most_at_once_isnt_best():
    assert fewest_arrows([[1, 2], [2, 4], [2, 4], [3, 5], [3, 5], [5, 6]]) == 2
