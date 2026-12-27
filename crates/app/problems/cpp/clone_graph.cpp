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
    
}
