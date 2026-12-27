// Largest Rectangle in Histogram
//
// The numbers are the heights of bars next to each other, each 1 wide. Find the
// biggest rectangle that fits inside them, and return its area. It must be quick for
// long lists too. Some numbers are nearly as big as their type allows, so mind
// overflow along the way. The result always fits.
//
// [2, 1, 5, 6, 2, 3] -> 10, using 5 and 6 up to height 5
//
// https://leetcode.com/problems/largest-rectangle-in-histogram
// Press Cmd+B to run the tests, which are in tests/test_largest_rectangle_in_histogram.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int largest(vector<int>& heights) {
    int best = 0;
    // Where each bar starts that still goes on, and its height.
    vector<pair<int, int>> open;
    for (int i = 0; i <= heights.size(); i++) {
        int height = i < heights.size() ? heights[i] : 0, start = i;
        while (!open.empty() && open.back().second >= height) {
            start = open.back().first;
            best = max(best, open.back().second * (i - start));
            open.pop_back();
        }
        open.push_back({start, height});
    }
    return best;
}
