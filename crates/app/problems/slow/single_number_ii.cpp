// Single Number II
//
// Every number is in the list exactly three times, except for one that's there once.
// Return that one. Can you do it with only a few extra variables? The list can be very
// long, so counting each number separately is too slow. Some numbers are nearly as big
// as their type allows, so mind overflow along the way. The result always fits.
//
// [2, 2, 3, 2] -> 3
//
// https://leetcode.com/problems/single-number-ii
// Press Cmd+B to run the tests, which are in tests/test_single_number_ii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int find_single(vector<int>& numbers) {
    for (int n : numbers)
        if (count(numbers.begin(), numbers.end(), n) == 1) return n;
    return 0;
}
