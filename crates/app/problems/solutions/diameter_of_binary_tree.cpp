// Diameter of Binary Tree
//
// Find the longest path between any two nodes of the tree, and return how many steps
// it has. It doesn't need to go through the root.
//
// https://leetcode.com/problems/diameter-of-binary-tree
// Press Cmd+B to run the tests, which are in tests/test_diameter_of_binary_tree.cpp.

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

int height(TreeNode* node, int& best) {
    if (!node) return 0;
    int left = height(node->left, best), right = height(node->right, best);
    best = max(best, left + right);
    return max(left, right) + 1;
}

int diameter(TreeNode* root) {
    int best = 0;
    height(root, best);
    return best;
}
