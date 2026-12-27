// Find First and Last Position of Element in Sorted Array
//
// The numbers are in order. Return the first and the last position of the target, or
// [-1, -1] if it isn't there. Halve what's left to search each time, instead of
// looking at every number. Copying a part counts as looking at everything in it. Some
// numbers are nearly as big as their type allows, so mind overflow along the way. The
// result always fits.
//
// [5, 7, 7, 8, 8, 10] and 8 -> [3, 4]
//
// https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array
// Press Cmd+B to run the tests, which are in tests/test_find_first_and_last_position_of_element_in_sorted_array.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

// The name of this mustn't clash with anything in the tests.
bool test(vector<int>& numbers, int i, int target) { return numbers[i] >= target; }

int first(vector<int>& numbers, long long target) {
    int low = 0, high = numbers.size();
    while (low < high) {
        int middle = low + (high - low) / 2;
        if (target > INT_MAX || !test(numbers, middle, target)) low = middle + 1;
        else high = middle;
    }
    return low;
}

vector<int> positions(vector<int>& numbers, int target) {
    int start = first(numbers, target), end = first(numbers, target + 1LL);
    if (start == end) return {-1, -1};
    return {start, end - 1};
}
