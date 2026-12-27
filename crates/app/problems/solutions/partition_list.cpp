// Partition List
//
// Put all nodes smaller than x before the others. Within both parts, the nodes keep
// the order they had. Return the first node.
//
// 1 -> 4 -> 3 -> 2 -> 5 -> 2 with x = 3 gives 1 -> 2 -> 2 -> 4 -> 3 -> 5
//
// https://leetcode.com/problems/partition-list
// Press Cmd+B to run the tests, which are in tests/test_partition_list.cpp.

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

ListNode* partition(ListNode* head, int x) {
    ListNode small, big;
    ListNode *a = &small, *b = &big;
    for (; head; head = head->next) {
        ListNode*& end = head->val < x ? a : b;
        end = end->next = head;
    }
    b->next = nullptr;
    a->next = big.next;
    return small.next;
}
