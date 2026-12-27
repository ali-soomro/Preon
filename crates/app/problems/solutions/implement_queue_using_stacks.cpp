// Implement Queue using Stacks
//
// Build a queue, where the first thing added is the first to come out. Inside, use
// only two vectors as stacks: push_back and pop_back.
//
// https://leetcode.com/problems/implement-queue-using-stacks
// Press Cmd+B to run the tests, which are in tests/test_implement_queue_using_stacks.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class MyQueue {
public:
    void push(int x) { inbox.push_back(x); }
    int pop() {
        int first = peek();
        outbox.pop_back();
        return first;
    }
    int peek() {
        if (outbox.empty())
            for (; !inbox.empty(); inbox.pop_back()) outbox.push_back(inbox.back());
        return outbox.back();
    }
    bool empty() { return inbox.empty() && outbox.empty(); }
private:
    vector<int> inbox, outbox;
};
