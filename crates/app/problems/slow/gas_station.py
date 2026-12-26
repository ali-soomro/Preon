# Gas Station
#
# Petrol stations stand in a circle. At station i you get gas[i] litres, and driving
# on to the next one takes cost[i] litres. You start with an empty tank. Return the
# station from which you can drive all the way round, or -1 if there isn't one.
# There's never more than one. There can be very many stations, so trying each one as
# the start is too slow.
#
# gas [1, 2, 3, 4, 5] and cost [3, 4, 5, 1, 2] -> 3
#
# https://leetcode.com/problems/gas-station
# Press Cmd+B to run the tests.


def start_station(gas, cost):
    for start in range(len(gas)):
        tank = 0
        for i in range(len(gas)):
            at = (start + i) % len(gas)
            tank += gas[at] - cost[at]
            if tank < 0: break
        else: return start
    return -1


# ---- Tests ----


def test_example():
    assert start_station([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3


def test_not_enough():
    assert start_station([2, 3, 4], [3, 4, 3]) == -1


def test_one_station():
    assert start_station([5], [4]) == 0


def test_one_station_too_little():
    assert start_station([4], [5]) == -1


def test_the_last():
    assert start_station([1, 1, 4], [2, 2, 1]) == 2


def test_exactly_enough():
    assert start_station([3, 1, 1], [1, 2, 2]) == 0


def test_not_where_you_gain_most():
    assert start_station([3, 4, 1], [1, 1, 6]) == 0


def test_many_stations():
    assert start_station([2] * 30_000 + [0], [1] * 30_000 + [30_001]) == -1


def test_the_first_that_looks_good_isnt():
    assert start_station([2, 1, 5], [1, 3, 3]) == 2
