// Maximum Depth of Binary Tree
//
// Return how many levels the tree has. An empty tree has 0.
//
// https://leetcode.com/problems/maximum-depth-of-binary-tree
// Press Cmd+B to run the tests, which are in tests/test_maximum_depth_of_binary_tree.cpp.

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

int depth(TreeNode* root) {
    return root ? max(depth(root->left), depth(root->right)) + 1 : 0;
}
