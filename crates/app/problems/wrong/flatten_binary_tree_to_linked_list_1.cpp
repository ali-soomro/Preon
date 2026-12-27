// Flatten Binary Tree to Linked List
//
// Turn the tree into one long chain that only goes right, so that every left is
// nullptr. The order is: a node, then everything that was on its left, then everything
// that was on its right. Change the nodes themselves, without returning anything.
//
// https://leetcode.com/problems/flatten-binary-tree-to-linked-list
// Press Cmd+B to run the tests, which are in tests/test_flatten_binary_tree_to_linked_list.cpp.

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

void collect(TreeNode* node, vector<int>& found) {
    if (!node) return;
    found.push_back(node->val);
    collect(node->left, found);
    collect(node->right, found);
}

void flatten(TreeNode* root) {
    vector<int> found;
    collect(root, found);
    if (root) root->left = root->right = nullptr;
    for (int i = 1; i < found.size(); i++) root = root->right = new TreeNode(found[i]);
}
