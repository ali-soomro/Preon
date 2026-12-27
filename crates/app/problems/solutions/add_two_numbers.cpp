// Add Two Numbers
//
// Each linked list is a number with its digits backwards, so 342 is 2 -> 4 -> 3. Add
// the two numbers, and return the sum as a list of the same kind.
//
// 2 -> 4 -> 3 and 5 -> 6 -> 4 gives 7 -> 0 -> 8, because 342 + 465 = 807
//
// https://leetcode.com/problems/add-two-numbers
// Press Cmd+B to run the tests, which are in tests/test_add_two_numbers.cpp.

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

ListNode* add(ListNode* first, ListNode* second) {
    ListNode start;
    ListNode* end = &start;
    int carry = 0;
    while (first || second || carry) {
        if (first) {
            carry += first->val;
            first = first->next;
        }
        if (second) {
            carry += second->val;
            second = second->next;
        }
        end = end->next = new ListNode(carry % 10);
        carry /= 10;
    }
    return start.next;
}
