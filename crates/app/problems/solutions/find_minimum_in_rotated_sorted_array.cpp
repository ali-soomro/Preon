// Find Minimum in Rotated Sorted Array
//
// A list of different numbers was in order, and then some of them were moved from the
// start to the end, or none. Return the smallest number. Halve what's left to search
// each time, instead of looking at every number. Copying a part counts as looking at
// everything in it. Some numbers are nearly as big as their type allows, so mind
// overflow along the way. The result always fits.
//
// [3, 4, 5, 1, 2] -> 1
//
// https://leetcode.com/problems/find-minimum-in-rotated-sorted-array
// Press Cmd+B to run the tests, which are in tests/test_find_minimum_in_rotated_sorted_array.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int smallest(vector<int>& numbers) {
    int low = 0, high = numbers.size() - 1;
    while (low < high) {
        int middle = low + (high - low) / 2;
        if (numbers[middle] > numbers[high]) low = middle + 1;
        else high = middle;
    }
    return numbers[low];
}
