// Middle of the Linked List
//
// Return the node in the middle of the linked list. If there are two, return the
// second one.
//
// 1 -> 2 -> 3 -> 4 gives the node with 3
//
// https://leetcode.com/problems/middle-of-the-linked-list
// Press Cmd+B to run the tests, which are in tests/test_middle_of_the_linked_list.cpp.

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

ListNode* middle(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow;
}
