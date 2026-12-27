// Median of Two Sorted Arrays
//
// Both lists are in order, and one of them can be empty. Return the median of all the
// numbers together: the one in the middle, or the average of the two in the middle.
// Don't look at every number. Copying a part counts as looking at everything in it.
// Some numbers are nearly as big as their type allows, so mind overflow along the way.
// The result always fits.
//
// [1, 3] and [2] -> 2, and [1, 2] and [3, 4] -> 2.5
//
// https://leetcode.com/problems/median-of-two-sorted-arrays
// Press Cmd+B to run the tests, which are in tests/test_median_of_two_sorted_arrays.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

double median(vector<int>& first, vector<int>& second) {
    vector<int> both = first;
    both.insert(both.end(), second.begin(), second.end());
    sort(both.begin(), both.end());
    int half = both.size() / 2;
    return both.size() % 2 ? both[half] : (double(both[half - 1]) + both[half]) / 2;
}
