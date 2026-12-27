// Lowest Common Ancestor of a Binary Tree
//
// p and q are two nodes of the tree. Return the lowest node that has both of them
// below it. A node counts as being below itself. The values are all different, but in
// no particular order.
//
// https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree
// Press Cmd+B to run the tests, which are in tests/test_lowest_common_ancestor_of_a_binary_tree.cpp.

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
    if (!root || root == p || root == q) return root;
    TreeNode* left = common_ancestor(root->left, p, q);
    TreeNode* right = common_ancestor(root->right, p, q);
    if (left && right) return root;
    return left ? left : right;
}
