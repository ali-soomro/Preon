// Maximum Sum Circular Subarray
//
// The numbers stand in a circle, so the first comes after the last. Choose a run of
// neighbouring numbers with the biggest sum, and return that sum. The run has at least
// one number, and uses none of them twice. The list can be very long, so going through
// it again for every number is too slow.
//
// [5, -3, 5] -> 10, for the last and the first number
//
// https://leetcode.com/problems/maximum-sum-circular-subarray
// Press Cmd+B to run the tests, which are in tests/test_maximum_sum_circular_subarray.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int best_circle(vector<int>& numbers) {
    int best = numbers[0], n = numbers.size();
    for (int i = 0; i < n; i++) {
        int total = 0;
        for (int j = 0; j < n; j++) {
            total += numbers[(i + j) % n];
            best = max(best, total);
        }
    }
    return best;
}
