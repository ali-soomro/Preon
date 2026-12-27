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
    if (first.size() > second.size()) return median(second, first);
    int count = first.size() + second.size(), half = (count + 1) / 2, low = 0, high = first.size();
    while (true) {
        // The smaller half has i numbers from the first list and j from the second.
        int i = low + (high - low) / 2, j = half - i;
        int a = i ? first[i - 1] : INT_MIN, b = i < first.size() ? first[i] : INT_MAX;
        int c = j ? second[j - 1] : INT_MIN, d = j < second.size() ? second[j] : INT_MAX;
        if (a > d) high = i - 1;
        else if (c > b) low = i + 1;
        else if (count % 2) return max(a, c);
        else return (double(max(a, c)) + min(b, d)) / 2;
    }
}
