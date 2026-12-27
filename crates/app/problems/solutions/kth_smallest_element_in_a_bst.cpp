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

int kth_smallest(TreeNode* root, int k) {
    vector<TreeNode*> waiting;
    while (true) {
        for (; root; root = root->left) waiting.push_back(root);
        root = waiting.back();
        waiting.pop_back();
        if (--k == 0) return root->val;
        root = root->right;
    }
}
