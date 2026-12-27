// Two Sum II
//
// The numbers are in order. Find the two that add up to the target, and return their
// positions, the smaller one first. Here positions count from 1. There's always
// exactly one answer. Try it without storing anything extra. The list can be very
// long, so trying every pair is too slow. Some numbers are nearly as big as their type
// allows, so mind overflow along the way. The result always fits.
//
// [2, 7, 11, 15] and 9 -> [1, 2]
//
// https://leetcode.com/problems/two-sum-ii-input-array-is-sorted
// Press Cmd+B to run the tests, which are in tests/test_two_sum_ii_input_array_is_sorted.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<int> two_sum(vector<int>& numbers, int target) {
    int low = 0, high = numbers.size() - 1;
    while (numbers[low] + numbers[high] != target) {
        if (numbers[low] + numbers[high] < target) low++;
        else high--;
    }
    return {low + 1, high + 1};
}
