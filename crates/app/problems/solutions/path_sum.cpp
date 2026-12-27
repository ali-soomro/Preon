// Path Sum
//
// Return true if there's a way from the root down to a leaf whose values add up to the
// target. A leaf is a node with nothing below it. An empty tree has no ways at all.
//
// https://leetcode.com/problems/path-sum
// Press Cmd+B to run the tests, which are in tests/test_path_sum.cpp.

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

bool has_path(TreeNode* root, int target) {
    if (!root) return false;
    int left = target - root->val;
    if (!root->left && !root->right) return left == 0;
    return has_path(root->left, left) || has_path(root->right, left);
}
