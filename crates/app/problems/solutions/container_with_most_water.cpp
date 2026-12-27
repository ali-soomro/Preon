// Container With Most Water
//
// The numbers are the heights of thin walls, one step apart. Choose two walls to hold
// water between them. The water is as high as the lower wall and as wide as the
// distance between them. Return the most they can hold. It must be quick for long
// lists too.
//
// [1, 8, 6, 2, 5, 4, 8, 3, 7] -> 49: height 7, width 7
//
// https://leetcode.com/problems/container-with-most-water
// Press Cmd+B to run the tests, which are in tests/test_container_with_most_water.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int most_water(vector<int>& heights) {
    int low = 0, high = heights.size() - 1, best = 0;
    while (low < high) {
        best = max(best, (high - low) * min(heights[low], heights[high]));
        if (heights[low] < heights[high]) low++;
        else high--;
    }
    return best;
}
