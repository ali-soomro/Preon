// Longest Consecutive Sequence
//
// Find the longest run of numbers that follow each other, such as 1, 2, 3, 4. They can
// be anywhere in the list. Return how long the run is. Try it without sorting, so that
// the time only grows with the length of the list. Some numbers are nearly as big as
// their type allows, so mind overflow along the way. The result always fits.
//
// [100, 4, 200, 1, 3, 2] -> 4
//
// https://leetcode.com/problems/longest-consecutive-sequence
// Press Cmd+B to run the tests, which are in tests/test_longest_consecutive_sequence.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int longest_run(vector<int>& numbers) {
    unordered_set<int> there(numbers.begin(), numbers.end());
    int best = 0;
    for (int n : there) {
        if (there.count(n - 1)) continue;
        int end = n;
        while (there.count(end)) end++;
        best = max(best, end - n);
    }
    return best;
}
