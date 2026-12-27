// Construct Binary Tree from Preorder and Inorder Traversal
//
// Both lists have the values of the same tree, which are all different. preorder lists
// each node, then its left side, then its right side. inorder lists each node's left
// side, then the node, then its right side. Rebuild the tree and return its root.
//
// https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal
// Press Cmd+B to run the tests, which are in tests/test_construct_binary_tree_from_preorder_and_inorder_traversal.cpp.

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

TreeNode* build(vector<int>& preorder, vector<int>& inorder) {
    
}
