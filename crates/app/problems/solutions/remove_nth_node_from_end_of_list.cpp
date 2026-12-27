// Remove Nth Node from End of List
//
// Remove the n-th node counted from the end, where 1 is the last. Return the first
// node of what's left, or nullptr if nothing is. Try to go through the list only once.
//
// 1 -> 2 -> 3 -> 4 -> 5 and 2 gives 1 -> 2 -> 3 -> 5
//
// https://leetcode.com/problems/remove-nth-node-from-end-of-list
// Press Cmd+B to run the tests, which are in tests/test_remove_nth_node_from_end_of_list.cpp.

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

ListNode* remove_from_end(ListNode* head, int n) {
    ListNode start(0, head);
    ListNode *slow = &start, *fast = &start;
    while (n--) fast = fast->next;
    while (fast->next) {
        slow = slow->next;
        fast = fast->next;
    }
    slow->next = slow->next->next;
    return start.next;
}
