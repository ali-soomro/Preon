// Gas Station
//
// Petrol stations stand in a circle. At station i you get gas[i] litres, and driving
// on to the next one takes cost[i] litres. You start with an empty tank. Return the
// station from which you can drive all the way round, or -1 if there isn't one.
// There's never more than one. There can be very many stations, so trying each one as
// the start is too slow.
//
// gas [1, 2, 3, 4, 5] and cost [3, 4, 5, 1, 2] -> 3
//
// https://leetcode.com/problems/gas-station
// Press Cmd+B to run the tests, which are in tests/test_gas_station.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int start_station(vector<int>& gas, vector<int>& cost) {
    int size = gas.size();
    for (int start = 0; start < size; start++) {
        int tank = 0, i = 0;
        for (; i < size; i++) {
            int at = start + i < size ? start + i : start + i - size;
            tank += gas[at] - cost[at];
            if (tank < 0) break;
        }
        if (i == size) return start;
    }
    return -1;
}
