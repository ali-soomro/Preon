// Remove Duplicates from Sorted Array
//
// The list is in order. Keep each number once, and return how many different ones
// there are. They must be at the start of the same list, still in order. What comes
// after them doesn't matter.
//
// [1, 1, 2] -> 2, and the list starts with [1, 2]
//
// https://leetcode.com/problems/remove-duplicates-from-sorted-array
// Press Cmd+B to run the tests, which are in tests/test_remove_duplicates_from_sorted_array.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int remove_duplicates(vector<int>& numbers) {
    int kept = 0;
    for (int n : numbers)
        if (!kept || numbers[kept - 1] != n) numbers[kept++] = n;
    return kept;
}
