// Kth Smallest Element in a BST
//
// In a binary search tree, everything on a node's left is smaller and everything on
// its right is bigger. Return the k-th smallest value, where 1 means the smallest.
//
// https://leetcode.com/problems/kth-smallest-element-in-a-bst
// Press Cmd+B to run the tests, which are in tests/test_kth_smallest_element_in_a_bst.cpp.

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

vector<int> found;

void collect(TreeNode* node) {
    if (!node) return;
    collect(node->left);
    found.push_back(node->val);
    collect(node->right);
}

int kth_smallest(TreeNode* root, int k) {
    collect(root);
    return found[k - 1];
}
