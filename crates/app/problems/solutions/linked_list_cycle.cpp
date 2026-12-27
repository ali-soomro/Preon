// Linked List Cycle
//
// Return true if following next from the first node would go round in a loop forever,
// and false if it reaches the end. Try to do it without remembering every node.
//
// https://leetcode.com/problems/linked-list-cycle
// Press Cmd+B to run the tests, which are in tests/test_linked_list_cycle.cpp.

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

bool has_cycle(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}
