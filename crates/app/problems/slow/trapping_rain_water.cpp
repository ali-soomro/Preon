// Trapping Rain Water
//
// Each number is the height of a wall that's 1 wide. After it rains, water stays
// wherever there's something higher on both sides. Return how much stays in total. It
// must be quick for long lists too.
//
// [3, 0, 2] -> 2
//
// https://leetcode.com/problems/trapping-rain-water
// Press Cmd+B to run the tests, which are in tests/test_trapping_rain_water.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int water(vector<int>& heights) {
    int total = 0;
    for (int i = 0; i < heights.size(); i++) {
        int left = 0, right = 0;
        for (int j = 0; j <= i; j++) left = max(left, heights[j]);
        for (int j = i; j < heights.size(); j++) right = max(right, heights[j]);
        total += min(left, right) - heights[i];
    }
    return total;
}
