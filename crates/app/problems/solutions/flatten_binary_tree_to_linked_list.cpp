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

void flatten(TreeNode* root) {
    for (TreeNode* node = root; node; node = node->right) {
        if (!node->left) continue;
        TreeNode* end = node->left;
        while (end->right) end = end->right;
        end->right = node->right;
        node->right = node->left;
        node->left = nullptr;
    }
}
