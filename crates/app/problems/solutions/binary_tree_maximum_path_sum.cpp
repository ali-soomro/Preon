// Binary Tree Maximum Path Sum
//
// A path goes from node to node along the lines of the tree, and visits each node at
// most once. It can start and end anywhere, and needn't pass the root, but it has at
// least one node. Return the biggest sum of a path.
//
// https://leetcode.com/problems/binary-tree-maximum-path-sum
// Press Cmd+B to run the tests, which are in tests/test_binary_tree_maximum_path_sum.cpp.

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

// The best sum of a path that starts here and goes down.
int down(TreeNode* node, int& best) {
    if (!node) return 0;
    int left = max(0, down(node->left, best)), right = max(0, down(node->right, best));
    best = max(best, left + node->val + right);
    return node->val + max(left, right);
}

int best_path(TreeNode* root) {
    int best = INT_MIN;
    down(root, best);
    return best;
}
