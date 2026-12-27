// Construct Binary Tree from Inorder and Postorder Traversal
//
// Rebuild a tree from two lists of its values, which are all different. The first
// lists everything on a node's left, then the node, then everything on its right. The
// second lists the left side, the right side, and then the node. Return the root.
//
// https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal
// Press Cmd+B to run the tests, which are in tests/test_construct_binary_tree_from_inorder_and_postorder_traversal.cpp.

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

TreeNode* build_tree(vector<int>& inorder, vector<int>& postorder) {
    
}
