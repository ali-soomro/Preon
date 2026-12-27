// Minimum Absolute Difference in BST
//
// In a binary search tree, everything on a node's left is smaller and everything on
// its right is bigger. Return the smallest difference between any two values. There
// are at least two nodes. Some numbers are nearly as big as their type allows, so mind
// overflow along the way. The result always fits.
//
// https://leetcode.com/problems/minimum-absolute-difference-in-bst
// Press Cmd+B to run the tests, which are in tests/test_minimum_absolute_difference_in_bst.cpp.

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

// Goes through the values in order. last is the node before this one.
void compare(TreeNode* node, TreeNode*& last, int& best) {
    if (!node) return;
    compare(node->left, last, best);
    if (last) best = min(best, node->val - last->val);
    last = node;
    compare(node->right, last, best);
}

int smallest_gap(TreeNode* root) {
    TreeNode* last = nullptr;
    int best = INT_MAX;
    compare(root, last, best);
    return best;
}
