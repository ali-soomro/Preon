// Maximum Profit in Job Scheduling
//
// Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job
// at a time, but one can start at the moment another ends. Return the most you can
// earn. Working out the same thing again and again is too slow.
//
// https://leetcode.com/problems/maximum-profit-in-job-scheduling
// Press Cmd+B to run the tests, which are in tests/test_maximum_profit_in_job_scheduling.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int go(vector<int>& starts, vector<int>& ends, vector<int>& profits, vector<int>& order, int i, int free) {
    if (i == order.size()) return 0;
    int skip = go(starts, ends, profits, order, i + 1, free), job = order[i];
    if (starts[job] < free) return skip;
    return max(skip, go(starts, ends, profits, order, i + 1, ends[job]) + profits[job]);
}

int best_profit(vector<int>& starts, vector<int>& ends, vector<int>& profits) {
    vector<int> order;
    for (int i = 0; i < starts.size(); i++) order.push_back(i);
    sort(order.begin(), order.end(), [&](int a, int b) { return starts[a] < starts[b]; });
    return go(starts, ends, profits, order, 0, 0);
}
