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
    ListNode start;
    while (head) {
        ListNode* node = head;
        head = head->next;
        ListNode* before = &start;
        while (before->next && before->next->val < node->val) before = before->next;
        node->next = before->next;
        before->next = node;
    }
    return start.next;
}
