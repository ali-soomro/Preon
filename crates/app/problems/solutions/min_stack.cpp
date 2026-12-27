// Min Stack
//
// Build a stack that also knows its smallest value. Every method must be quick,
// however much is on the stack, so don't search it for the smallest. Some numbers are
// nearly as big as their type allows, so mind overflow along the way. The result
// always fits.
//
// https://leetcode.com/problems/min-stack
// Press Cmd+B to run the tests, which are in tests/test_min_stack.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class MinStack {
public:
    void push(int x) { items.push_back({x, items.empty() ? x : min(x, items.back().second)}); }
    void pop() { items.pop_back(); }
    int top() { return items.back().first; }
    int get_min() { return items.back().second; }
private:
    vector<pair<int, int>> items;
};
