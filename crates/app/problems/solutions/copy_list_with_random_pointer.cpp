// Copy List with Random Pointer
//
// Besides next, every node of this linked list has random, which leads to any node of
// the list, or nullptr. Copy the whole list. The copy must consist of new nodes only,
// so its random links lead to new nodes too. Return its first node. The original must
// stay as it is.
//
// https://leetcode.com/problems/copy-list-with-random-pointer
// Press Cmd+B to run the tests, which are in tests/test_copy_list_with_random_pointer.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

struct Node {
    int val;
    Node *next, *random;
    Node(int val, Node* next = nullptr, Node* random = nullptr) : val(val), next(next), random(random) {}
};

Node* copy_list(Node* head) {
    unordered_map<Node*, Node*> copies = {{nullptr, nullptr}};
    for (Node* node = head; node; node = node->next) copies[node] = new Node(node->val);
    for (Node* node = head; node; node = node->next) {
        copies[node]->next = copies[node->next];
        copies[node]->random = copies[node->random];
    }
    return copies[head];
}
