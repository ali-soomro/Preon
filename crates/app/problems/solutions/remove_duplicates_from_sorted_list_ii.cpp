// Remove Duplicates from Sorted List II
//
// The list is in order. Remove every value that appears more than once completely, so
// that only the values that were there once are left. Return the first node, or
// nullptr if nothing is left.
//
// 1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 5 gives 1 -> 2 -> 5
//
// https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii
// Press Cmd+B to run the tests, which are in tests/test_remove_duplicates_from_sorted_list_ii.cpp.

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

ListNode* drop_repeated(ListNode* head) {
    ListNode start(0, head);
    ListNode* before = &start;
    while (ListNode* node = before->next) {
        if (!node->next || node->next->val != node->val) {
            before = node;
            continue;
        }
        int repeated = node->val;
        while (node && node->val == repeated) node = node->next;
        before->next = node;
    }
    return start.next;
}
