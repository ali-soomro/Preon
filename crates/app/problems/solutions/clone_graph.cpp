// Clone Graph
//
// Every node has a value and a list of neighbours, and you can get from any node to
// all the others. Copy the whole graph. The copy must consist of new nodes only.
// Return the copy of the node you're given, or nullptr if there isn't one. The values
// are all different.
//
// https://leetcode.com/problems/clone-graph
// Press Cmd+B to run the tests, which are in tests/test_clone_graph.cpp.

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
    vector<Node*> neighbors;
    Node(int val = 0) : val(val) {}
};

Node* clone(Node* node) {
    if (!node) return nullptr;
    unordered_map<Node*, Node*> copies = {{node, new Node(node->val)}};
    vector<Node*> waiting = {node};
    for (int i = 0; i < waiting.size(); i++) {
        Node* old = waiting[i];
        for (Node* other : old->neighbors) {
            if (!copies.count(other)) {
                copies[other] = new Node(other->val);
                waiting.push_back(other);
            }
            copies[old]->neighbors.push_back(copies[other]);
        }
    }
    return copies[node];
}
