// Remove Duplicates from Sorted Array II
//
// The list is in order. Keep each number at most twice, and return how many are left.
// They must be at the start of the same list, still in order. What comes after them
// doesn't matter. Try it without making a second list.
//
// [1, 1, 1, 2, 2, 3] -> 5, and the list starts with [1, 1, 2, 2, 3]
//
// https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii
// Press Cmd+B to run the tests, which are in tests/test_remove_duplicates_from_sorted_array_ii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int remove_extras(vector<int>& numbers) {
    int kept = 0;
    for (int n : numbers)
        if (kept < 2 || numbers[kept - 2] != n) numbers[kept++] = n;
    return kept;
}
