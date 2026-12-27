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

int best_profit(vector<int>& starts, vector<int>& ends, vector<int>& profits) {
    vector<int> order;
    for (int i = 0; i < starts.size(); i++) order.push_back(i);
    sort(order.begin(), order.end(), [&](int a, int b) { return ends[a] < ends[b]; });
    // The most you can have earned by each of these times.
    vector<pair<int, int>> best = {{0, 0}};
    for (int i : order) {
        auto before = prev(upper_bound(best.begin(), best.end(), pair{starts[i], INT_MAX}));
        int total = before->second + profits[i];
        if (total > best.back().second) best.push_back({ends[i], total});
    }
    return best.back().second;
}
