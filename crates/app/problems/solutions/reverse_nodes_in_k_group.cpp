// Reverse Nodes in k-Group
//
// Turn around the first k nodes, then the next k, and so on. If fewer than k are left
// at the end, they stay in their order. Move the nodes themselves instead of changing
// their values. Return the first node.
//
// 1 -> 2 -> 3 -> 4 -> 5 with k = 2 gives 2 -> 1 -> 4 -> 3 -> 5
//
// https://leetcode.com/problems/reverse-nodes-in-k-group
// Press Cmd+B to run the tests, which are in tests/test_reverse_nodes_in_k_group.cpp.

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

ListNode* reverse_groups(ListNode* head, int k) {
    ListNode start(0, head);
    ListNode* before = &start;
    while (true) {
        ListNode* end = before;
        for (int i = 0; i < k; i++) {
            end = end->next;
            if (!end) return start.next;
        }
        ListNode* node = before->next;
        for (int i = 1; i < k; i++) {
            ListNode* moved = node->next;
            node->next = moved->next;
            moved->next = before->next;
            before->next = moved;
        }
        before = node;
    }
}
