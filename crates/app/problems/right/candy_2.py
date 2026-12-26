# Candy
#
# Children stand in a row, each with a rating. Everyone gets at least one sweet, and a
# child with a higher rating than the one next to them gets more sweets than that
# neighbour. Return the smallest number of sweets you need. There can be very many
# children.
#
# [1, 0, 2] -> 5, handing out 2, 1 and 2
#
# https://leetcode.com/problems/candy
# Press Cmd+B to run the tests.


def fewest_sweets(r):
    t=1; up=down=peak=0
    for a,b in zip(r,r[1:]):
        if b>a: up+=1; down=0; peak=up; t+=1+up
        elif a==b: up=down=peak=0; t+=1
        else: up=0; down+=1; t+=1+down-(1 if peak>=down else 0)
    return t


# ---- Tests ----


def test_example():
    assert fewest_sweets([1, 0, 2]) == 5


def test_equal_neighbours():
    assert fewest_sweets([1, 2, 2]) == 4


def test_one_child():
    assert fewest_sweets([3]) == 1


def test_falling():
    assert fewest_sweets([5, 4, 3, 2, 1]) == 15


def test_all_equal():
    assert fewest_sweets([2, 2, 2]) == 3


def test_up_and_then_down():
    assert fewest_sweets([1, 3, 4, 5, 2]) == 11


def test_two_hills():
    assert fewest_sweets([1, 2, 87, 87, 87, 2, 1]) == 13


def test_many_children():
    assert fewest_sweets(list(range(5_000, 0, -1)) * 10) == 125_025_000


def test_both_sides_equally_long():
    assert fewest_sweets([1, 2, 1]) == 4
