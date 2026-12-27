// Longest Increasing Subsequence
//
// Leave out as many numbers as you like, without changing the order of the rest, so
// that what's left keeps getting bigger. Return the most numbers that can be left.
// Some numbers are nearly as big as their type allows, so mind overflow along the way.
// The result always fits.
//
// [10, 9, 2, 5, 3, 7, 101, 18] -> 4, for example 2, 3, 7, 18
//
// https://leetcode.com/problems/longest-increasing-subsequence
// Press Cmd+B to run the tests, which are in tests/test_longest_increasing_subsequence.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int longest_rise(vector<int>& numbers) {
    // ends[i] is the smallest number that a rise of i + 1 numbers can end with.
    vector<int> ends;
    for (int n : numbers) {
        auto at = lower_bound(ends.begin(), ends.end(), n);
        if (at == ends.end()) ends.push_back(n);
        else *at = n;
    }
    return ends.size();
}
