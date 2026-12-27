// Merge k Sorted Lists
//
// You get a list of linked lists, each of them in order. Join them all into one linked
// list that's in order, and return its first node, or nullptr if there's nothing in
// them. Some of them can be empty (nullptr).
//
// https://leetcode.com/problems/merge-k-sorted-lists
// Press Cmd+B to run the tests, which are in tests/test_merge_k_sorted_lists.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

struct ListNode {
    int val;
    ListNode* next;
    ListNode(int val = 0, ListNode* next = nullptr) : val(val), next(next) {}
};

ListNode* merge_all(vector<ListNode*>& lists) {
    auto later = [](ListNode* a, ListNode* b) { return a->val > b->val; };
    priority_queue<ListNode*, vector<ListNode*>, decltype(later)> waiting(later);
    for (ListNode* list : lists)
        if (list) waiting.push(list);
    ListNode start;
    ListNode* end = &start;
    while (!waiting.empty()) {
        end = end->next = waiting.top();
        waiting.pop();
        if (end->next) waiting.push(end->next);
    }
    return start.next;
}
