// Binary Tree Zigzag Level Order Traversal
//
// Return the values of each level as a list, from top to bottom. The first level goes
// from left to right, the next from right to left, and so on, switching every time. An
// empty tree gives an empty list.
//
// https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal
// Press Cmd+B to run the tests, which are in tests/test_binary_tree_zigzag_level_order_traversal.cpp.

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

vector<vector<int>> zigzag_levels(TreeNode* root) {
    
}
