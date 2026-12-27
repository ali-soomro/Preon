// Search in Rotated Sorted Array
//
// The numbers were in order, and then some from the start were moved to the end: [0,
// 1, 2, 4, 5] could be [4, 5, 0, 1, 2]. They're all different. Return the target's
// position, or -1. Look at as few numbers as you can.
//
// [4, 5, 6, 7, 0, 1, 2] and 0 -> 4
//
// https://leetcode.com/problems/search-in-rotated-sorted-array
// Press Cmd+B to run the tests, which are in tests/test_search_in_rotated_sorted_array.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int search(vector<int>& numbers, int target) {
    for (int i = 0; i < numbers.size(); i++)
        if (numbers[i] == target) return i;
    return -1;
}
