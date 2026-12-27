// Task Scheduler
//
// Each letter is a kind of task, and each task takes 1 minute. Between two tasks of
// the same kind there must be at least wait minutes, in which you can do other kinds
// or nothing. The order is up to you. Return the fewest minutes in which everything
// can be done.
//
// "AAABBB" with wait 2 -> 8: A B _ A B _ A B
//
// https://leetcode.com/problems/task-scheduler
// Press Cmd+B to run the tests, which are in tests/test_task_scheduler.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int shortest_time(string tasks, int wait) {
    int counts[256] = {}, most = 0, groups = 0;
    for (unsigned char task : tasks) most = max(most, ++counts[task]);
    for (int count : counts) groups += count == most;
    return max((int)tasks.size(), (most - 1) * (wait + 1) + groups);
}
