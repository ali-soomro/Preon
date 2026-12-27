// Serialize and Deserialize Binary Tree
//
// Turn a tree into text, and turn that text back into the same tree. How the text
// looks is up to you. An empty tree is nullptr. The values are whole numbers. Some
// numbers are nearly as big as their type allows, so mind overflow along the way. The
// result always fits.
//
// https://leetcode.com/problems/serialize-and-deserialize-binary-tree
// Press Cmd+B to run the tests, which are in tests/test_serialize_and_deserialize_binary_tree.cpp.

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

string serialize(TreeNode* root) {
    
}

// Return the root of the tree.
TreeNode* deserialize(string text) {
    
}
