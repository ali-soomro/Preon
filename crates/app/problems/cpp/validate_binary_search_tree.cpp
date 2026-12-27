// Validate Binary Search Tree
//
// Return true if, for every node, everything on its left is smaller and everything on
// its right is bigger. That includes nodes further down, not just the two directly
// below. The values can be as small and as big as fits in 32 bits.
//
// https://leetcode.com/problems/validate-binary-search-tree
// Press Cmd+B to run the tests, which are in tests/test_validate_binary_search_tree.cpp.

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

bool is_search_tree(TreeNode* root) {
    
}
