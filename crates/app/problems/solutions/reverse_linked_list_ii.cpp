// Reverse Linked List II
//
// Turn around only the part of the list from position left to position right, both
// included. Here positions count from 1. Return the first node of the list.
//
// 1 -> 2 -> 3 -> 4 -> 5 from 2 to 4 gives 1 -> 4 -> 3 -> 2 -> 5
//
// https://leetcode.com/problems/reverse-linked-list-ii
// Press Cmd+B to run the tests, which are in tests/test_reverse_linked_list_ii.cpp.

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

ListNode* reverse_part(ListNode* head, int left, int right) {
    ListNode start(0, head);
    ListNode* before = &start;
    for (int i = 1; i < left; i++) before = before->next;
    ListNode* node = before->next;
    for (int i = left; i < right; i++) {
        ListNode* moved = node->next;
        node->next = moved->next;
        moved->next = before->next;
        before->next = moved;
    }
    return start.next;
}
