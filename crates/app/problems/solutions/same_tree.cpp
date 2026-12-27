// Same Tree
//
// Return true if both trees have the same shape, with the same values in the same
// places. Either can be empty (nullptr).
//
// https://leetcode.com/problems/same-tree
// Press Cmd+B to run the tests, which are in tests/test_same_tree.cpp.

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

bool same_tree(TreeNode* first, TreeNode* second) {
    if (!first || !second) return first == second;
    return first->val == second->val && same_tree(first->left, second->left) && same_tree(first->right, second->right);
}
