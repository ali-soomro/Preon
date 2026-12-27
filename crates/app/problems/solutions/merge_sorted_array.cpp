// Merge Sorted Array
//
// Both lists are in order. The first has m numbers followed by n zeros that only make
// room, and the second has n numbers. Merge them all into the first list, in order, by
// changing it without returning anything.
//
// [1, 2, 3, 0, 0, 0] and [2, 5, 6] becomes [1, 2, 2, 3, 5, 6]
//
// https://leetcode.com/problems/merge-sorted-array
// Press Cmd+B to run the tests, which are in tests/test_merge_sorted_array.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void merge(vector<int>& first, int m, vector<int>& second, int n) {
    while (n) {
        if (m && first[m - 1] > second[n - 1]) {
            first[m + n - 1] = first[m - 1];
            m--;
        } else {
            first[m + n - 1] = second[n - 1];
            n--;
        }
    }
}
