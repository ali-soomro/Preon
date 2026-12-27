// Rotate List
//
// Move every node k places to the right. Nodes that fall off the end come back at the
// start. Return the first node. k can be much more than the length of the list. Some
// numbers are nearly as big as their type allows, so mind overflow along the way. The
// result always fits.
//
// 1 -> 2 -> 3 -> 4 -> 5 and 2 gives 4 -> 5 -> 1 -> 2 -> 3
//
// https://leetcode.com/problems/rotate-list
// Press Cmd+B to run the tests, which are in tests/test_rotate_list.cpp.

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

ListNode* rotate_list(ListNode* head, int k) {
    
}
