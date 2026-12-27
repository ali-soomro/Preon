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
    int low = 0, high = heights.size() - 1, left = 0, right = 0, total = 0;
    while (low < high) {
        if (heights[low] < heights[high]) {
            left = max(left, heights[low]);
            total += left - heights[low++];
        } else {
            right = max(right, heights[high]);
            total += right - heights[high--];
        }
    }
    return total;
}
