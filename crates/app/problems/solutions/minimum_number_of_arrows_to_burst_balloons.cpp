// Minimum Number of Arrows to Burst Balloons
//
// Each balloon covers the wall from its first number to its second, both included. An
// arrow shot straight up at any point bursts every balloon that covers that point.
// Return the smallest number of arrows that bursts them all. The numbers can be as
// small and as big as fits in 32 bits.
//
// [[10, 16], [2, 8], [1, 6], [7, 12]] -> 2, for example at 6 and 11
//
// https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons
// Press Cmd+B to run the tests, which are in tests/test_minimum_number_of_arrows_to_burst_balloons.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int fewest_arrows(vector<vector<int>>& balloons) {
    sort(balloons.begin(), balloons.end(), [](auto& a, auto& b) { return a[1] < b[1]; });
    int count = 0, at = 0;
    for (auto& balloon : balloons)
        if (!count || balloon[0] > at) {
            count++;
            at = balloon[1];
        }
    return count;
}
