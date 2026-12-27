// Binary Tree Level Order Traversal
//
// Return the tree's values level by level, from the top down. Each level is a list,
// from left to right. An empty tree gives an empty list.
//
// https://leetcode.com/problems/binary-tree-level-order-traversal
// Press Cmd+B to run the tests, which are in tests/test_binary_tree_level_order_traversal.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int val = 0, TreeNode* left = nullptr, TreeNode* right = nullptr) : val(val), left(left), right(right) {}
};

vector<vector<int>> levels(TreeNode* root) {
    
}
