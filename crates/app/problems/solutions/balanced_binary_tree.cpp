// Balanced Binary Tree
//
// Return true if, at every node in the tree, the heights of the left and right side
// differ by at most 1. An empty tree is balanced.
//
// https://leetcode.com/problems/balanced-binary-tree
// Press Cmd+B to run the tests, which are in tests/test_balanced_binary_tree.cpp.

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

int height(TreeNode* node) {
    if (!node) return 0;
    int left = height(node->left), right = height(node->right);
    if (left < 0 || right < 0 || abs(left - right) > 1) return -1;
    return max(left, right) + 1;
}

bool is_balanced(TreeNode* root) {
    return height(root) >= 0;
}
