// Symmetric Tree
//
// Return true if the left half of the tree is the mirror image of the right half.
//
// https://leetcode.com/problems/symmetric-tree
// Press Cmd+B to run the tests, which are in tests/test_symmetric_tree.cpp.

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

bool is_symmetric(TreeNode* root) {
    
}
