// Sort List
//
// Put the linked list in order, from the smallest to the biggest, and return its first
// node. It must be quick for long lists too, so moving one node at a time to its place
// isn't enough. Lists can have 40,000 nodes, so join sorted parts with a loop:
// recursion would go too deep. Some numbers are nearly as big as their type allows, so
// mind overflow along the way. The result always fits.
//
// 4 -> 2 -> 1 -> 3 gives 1 -> 2 -> 3 -> 4
//
// https://leetcode.com/problems/sort-list
// Press Cmd+B to run the tests, which are in tests/test_sort_list.cpp.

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

ListNode* sort_list(ListNode* head) {
    if (!head || !head->next) return head;
    ListNode *slow = head, *fast = head->next;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    ListNode* second = slow->next;
    slow->next = nullptr;
    ListNode *a = sort_list(head), *b = sort_list(second);
    ListNode start;
    ListNode* end = &start;
    while (a && b) {
        ListNode*& smaller = a->val <= b->val ? a : b;
        end = end->next = smaller;
        smaller = smaller->next;
    }
    end->next = a ? a : b;
    return start.next;
}
