// Merge Intervals
//
// Each interval is [start, end], in no particular order. Join all that overlap or
// touch, and return what's left, ordered by start.
//
// [[1, 3], [2, 6], [8, 10]] -> [[1, 6], [8, 10]]
//
// https://leetcode.com/problems/merge-intervals
// Press Cmd+B to run the tests, which are in tests/test_merge_intervals.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> merge(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> answer;
    for (auto& interval : intervals) {
        if (!answer.empty() && interval[0] <= answer.back()[1]) answer.back()[1] = max(answer.back()[1], interval[1]);
        else answer.push_back(interval);
    }
    return answer;
}
