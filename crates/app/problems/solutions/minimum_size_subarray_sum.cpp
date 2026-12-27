// Minimum Size Subarray Sum
//
// Find the shortest run of neighbouring numbers that adds up to the target or more.
// Return its length, or 0 if there isn't one. All the numbers are above zero. The list
// can be very long, so trying every start and end is too slow.
//
// 7 and [2, 3, 1, 2, 4, 3] -> 2, for 4 + 3
//
// https://leetcode.com/problems/minimum-size-subarray-sum
// Press Cmd+B to run the tests, which are in tests/test_minimum_size_subarray_sum.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int shortest_run(int target, vector<int>& numbers) {
    int best = INT_MAX, start = 0, total = 0;
    for (int i = 0; i < numbers.size(); i++) {
        total += numbers[i];
        while (total >= target) {
            best = min(best, i - start + 1);
            total -= numbers[start++];
        }
    }
    return best == INT_MAX ? 0 : best;
}
