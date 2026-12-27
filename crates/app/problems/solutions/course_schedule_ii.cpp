// Course Schedule II
//
// Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b
// before you can take a. Return an order in which you can take them all. Any order
// that works is fine. Return an empty list if there isn't one.
//
// 2 courses with [[1, 0]] -> [0, 1]
//
// https://leetcode.com/problems/course-schedule-ii
// Press Cmd+B to run the tests, which are in tests/test_course_schedule_ii.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<int> course_order(int count, vector<vector<int>>& needs) {
    vector<int> waiting_for(count), order;
    vector<vector<int>> opens(count);
    for (auto& need : needs) {
        waiting_for[need[0]]++;
        opens[need[1]].push_back(need[0]);
    }
    for (int i = 0; i < count; i++)
        if (!waiting_for[i]) order.push_back(i);
    for (int i = 0; i < order.size(); i++)
        for (int next : opens[order[i]])
            if (--waiting_for[next] == 0) order.push_back(next);
    if (order.size() < count) return {};
    return order;
}
