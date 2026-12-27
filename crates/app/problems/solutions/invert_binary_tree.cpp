// Invert Binary Tree
//
// Mirror the tree: swap the left and right side of every node. Return the root, which
// is nullptr for an empty tree.
//
// https://leetcode.com/problems/invert-binary-tree
// Press Cmd+B to run the tests, which are in tests/test_invert_binary_tree.cpp.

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

TreeNode* invert(TreeNode* root) {
    if (!root) return nullptr;
    TreeNode* left = invert(root->left);
    root->left = invert(root->right);
    root->right = left;
    return root;
}
