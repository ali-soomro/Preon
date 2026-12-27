// Reverse Linked List
//
// Turn the linked list around, and return its new first node. An empty list is
// nullptr.
//
// 1 -> 2 -> 3 becomes 3 -> 2 -> 1
//
// https://leetcode.com/problems/reverse-linked-list
// Press Cmd+B to run the tests, which are in tests/test_reverse_linked_list.cpp.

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

ListNode* reverse(ListNode* head) {
    ListNode* before = nullptr;
    while (head) {
        ListNode* next = head->next;
        head->next = before;
        before = head;
        head = next;
    }
    return before;
}
