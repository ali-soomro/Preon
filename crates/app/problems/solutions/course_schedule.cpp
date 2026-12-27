// Course Schedule
//
// Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b
// before you can take a. Return true if it's possible to finish them all.
//
// 2 courses with [[1, 0]] -> true, but with [[1, 0], [0, 1]] -> false
//
// https://leetcode.com/problems/course-schedule
// Press Cmd+B to run the tests, which are in tests/test_course_schedule.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool can_finish(int count, vector<vector<int>>& needs) {
    vector<int> waiting_for(count), ready;
    vector<vector<int>> opens(count);
    for (auto& need : needs) {
        waiting_for[need[0]]++;
        opens[need[1]].push_back(need[0]);
    }
    for (int i = 0; i < count; i++)
        if (!waiting_for[i]) ready.push_back(i);
    for (int i = 0; i < ready.size(); i++)
        for (int next : opens[ready[i]])
            if (--waiting_for[next] == 0) ready.push_back(next);
    return ready.size() == count;
}
