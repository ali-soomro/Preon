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

// Builds the part between low and high. The next root is always at the end of postorder, if the right side is built first.
TreeNode* build_part(int low, int high, vector<int>& postorder, unordered_map<int, int>& place) {
    if (low > high) return nullptr;
    TreeNode* root = new TreeNode(postorder.back());
    postorder.pop_back();
    int middle = place[root->val];
    root->right = build_part(middle + 1, high, postorder, place);
    root->left = build_part(low, middle - 1, postorder, place);
    return root;
}

TreeNode* build_tree(vector<int>& inorder, vector<int>& postorder) {
    unordered_map<int, int> place;
    for (int i = 0; i < inorder.size(); i++) place[inorder[i]] = i;
    return build_part(0, inorder.size() - 1, postorder, place);
}
