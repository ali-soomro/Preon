// Partition Equal Subset Sum
//
// Return true if the numbers can be divided into two groups with the same sum. Every
// number must be in one of them. They're all positive. Working out the same thing
// again and again is too slow.
//
// [1, 5, 11, 5] -> true: 11 and 1 + 5 + 5
//
// https://leetcode.com/problems/partition-equal-subset-sum
// Press Cmd+B to run the tests, which are in tests/test_partition_equal_subset_sum.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool can_partition(vector<int>& numbers) {
    int total = 0;
    for (int n : numbers) total += n;
    if (total % 2) return false;
    vector<bool> can(total / 2 + 1);
    can[0] = true;
    for (int n : numbers)
        for (int sum = total / 2; sum >= n; sum--)
            if (can[sum - n]) can[sum] = true;
    return can[total / 2];
}
