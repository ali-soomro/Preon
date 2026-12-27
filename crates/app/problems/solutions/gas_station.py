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
# Press Cmd+B to run the tests, which are in tests/test_gas_station.py.


def start_station(gas, cost):
    if sum(gas) < sum(cost): return -1
    start = tank = 0
    for i, (g, c) in enumerate(zip(gas, cost)):
        tank += g - c
        if tank < 0: start, tank = i + 1, 0
    return start
