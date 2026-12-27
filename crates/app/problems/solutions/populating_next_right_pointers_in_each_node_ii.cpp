// Populating Next Right Pointers in Each Node II
//
// Every node also has next, which is nullptr at first. Make it lead to the node
// directly to its right on the same level, even if that one has another parent or
// there's a gap between them. For the last node of a level it stays nullptr. Return
// the root.
//
// https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii
// Press Cmd+B to run the tests, which are in tests/test_populating_next_right_pointers_in_each_node_ii.cpp.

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
    Node *left, *right, *next;
    Node(int val, Node* left = nullptr, Node* right = nullptr, Node* next = nullptr) : val(val), left(left), right(right), next(next) {}
};

Node* connect(Node* root) {
    // Goes along one level by following next, while connecting the level below.
    for (Node* first = root; first;) {
        Node below(0);
        Node* end = &below;
        for (Node* node = first; node; node = node->next)
            for (Node* child : {node->left, node->right})
                if (child) end = end->next = child;
        first = below.next;
    }
    return root;
}
