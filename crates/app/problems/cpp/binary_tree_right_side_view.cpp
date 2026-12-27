// Binary Tree Right Side View
//
// Imagine standing to the right of the tree. Return the values you'd see from top to
// bottom: the last node of every level.
//
// https://leetcode.com/problems/binary-tree-right-side-view
// Press Cmd+B to run the tests, which are in tests/test_binary_tree_right_side_view.cpp.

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

vector<int> right_view(TreeNode* root) {
    
}
