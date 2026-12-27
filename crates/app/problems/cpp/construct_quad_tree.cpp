// Construct Quad Tree
//
// The grid is square, holds only 0 and 1, and its size is 1, 2, 4, 8 and so on.
// Describe it as a tree. If all cells are the same, it's a single leaf: is_leaf is
// true and val is the number in the cells. Otherwise split the grid into quarters:
// is_leaf is false, val can be anything, and the four quarters are described in the
// same way. Return the root.
//
// https://leetcode.com/problems/construct-quad-tree
// Press Cmd+B to run the tests, which are in tests/test_construct_quad_tree.cpp.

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
    bool is_leaf;
    Node *top_left, *top_right, *bottom_left, *bottom_right;
    Node(int val, bool is_leaf, Node* top_left = nullptr, Node* top_right = nullptr, Node* bottom_left = nullptr, Node* bottom_right = nullptr)
        : val(val), is_leaf(is_leaf), top_left(top_left), top_right(top_right), bottom_left(bottom_left), bottom_right(bottom_right) {}
};

Node* build(vector<vector<int>>& grid) {
    
}
