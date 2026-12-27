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

bool go(vector<int>& numbers, int i, int left) {
    if (i == numbers.size()) return left == 0;
    return go(numbers, i + 1, left + numbers[i]) || go(numbers, i + 1, left - numbers[i]);
}

bool can_partition(vector<int>& numbers) {
    return go(numbers, 0, 0);
}
