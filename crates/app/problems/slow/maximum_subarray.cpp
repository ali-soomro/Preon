// Maximum Subarray
//
// Choose one or more numbers that are next to each other, so that their sum is as big
// as possible. Return that sum. It must be quick for long lists too.
//
// [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6, from 4, -1, 2, 1
//
// https://leetcode.com/problems/maximum-subarray
// Press Cmd+B to run the tests, which are in tests/test_maximum_subarray.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int max_sum(vector<int>& numbers) {
    int best = numbers[0];
    for (int i = 0; i < numbers.size(); i++) {
        int total = 0;
        for (int j = i; j < numbers.size(); j++) best = max(best, total += numbers[j]);
    }
    return best;
}
