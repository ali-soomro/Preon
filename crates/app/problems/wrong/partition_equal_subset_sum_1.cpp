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

int memo[205][20005];

bool go(vector<int>& numbers, int i, int left) {
    if (left == 0) return true;
    if (left < 0 || i == numbers.size()) return false;
    int& known = memo[i][left];
    if (!known) known = go(numbers, i + 1, left - numbers[i]) || go(numbers, i + 1, left) ? 1 : 2;
    return known == 1;
}

bool can_partition(vector<int>& numbers) {
    int total = 0;
    for (int n : numbers) total += n;
    return total % 2 == 0 && go(numbers, 0, total / 2);
}
