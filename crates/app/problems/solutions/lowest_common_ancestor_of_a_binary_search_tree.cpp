// Lowest Common Ancestor of a Binary Search Tree
//
// In a binary search tree, everything on a node's left is smaller and everything on
// its right is bigger. p and q are two of its nodes. Return the lowest node that has
// both of them below it. A node counts as being below itself.
//
// https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree
// Press Cmd+B to run the tests, which are in tests/test_lowest_common_ancestor_of_a_binary_search_tree.cpp.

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

TreeNode* common_ancestor(TreeNode* root, TreeNode* p, TreeNode* q) {
    while (true) {
        if (p->val < root->val && q->val < root->val) root = root->left;
        else if (p->val > root->val && q->val > root->val) root = root->right;
        else return root;
    }
}
