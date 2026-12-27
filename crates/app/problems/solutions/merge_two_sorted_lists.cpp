// Merge Two Sorted Lists
//
// Both linked lists are already in order. Join them into one list that's in order too,
// and return its first node. Either list can be empty (nullptr).
//
// 1 -> 2 -> 4 and 1 -> 3 -> 4 gives 1 -> 1 -> 2 -> 3 -> 4 -> 4
//
// https://leetcode.com/problems/merge-two-sorted-lists
// Press Cmd+B to run the tests, which are in tests/test_merge_two_sorted_lists.cpp.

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

ListNode* merge(ListNode* first, ListNode* second) {
    ListNode start;
    ListNode* end = &start;
    while (first && second) {
        ListNode*& smaller = first->val <= second->val ? first : second;
        end = end->next = smaller;
        smaller = smaller->next;
    }
    end->next = first ? first : second;
    return start.next;
}
