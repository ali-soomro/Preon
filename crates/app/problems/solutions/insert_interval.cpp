// Insert Interval
//
// Each interval is [start, end]. They're in order and don't overlap. Add the new one,
// joining any that now overlap or touch, and return the list, still in order.
//
// [[1, 3], [6, 9]] and [2, 5] -> [[1, 5], [6, 9]]
//
// https://leetcode.com/problems/insert-interval
// Press Cmd+B to run the tests, which are in tests/test_insert_interval.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& added) {
    vector<vector<int>> answer;
    int i = 0, start = added[0], end = added[1];
    while (i < intervals.size() && intervals[i][1] < start) answer.push_back(intervals[i++]);
    for (; i < intervals.size() && intervals[i][0] <= end; i++) {
        start = min(start, intervals[i][0]);
        end = max(end, intervals[i][1]);
    }
    answer.push_back({start, end});
    while (i < intervals.size()) answer.push_back(intervals[i++]);
    return answer;
}
