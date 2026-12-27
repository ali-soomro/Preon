// Count Complete Tree Nodes
//
// Every level of this tree is full, except perhaps the last one, which is filled from
// the left. Return the number of nodes. Can you do it without visiting every one?
//
// https://leetcode.com/problems/count-complete-tree-nodes
// Press Cmd+B to run the tests, which are in tests/test_count_complete_tree_nodes.cpp.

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

int count_nodes(TreeNode* root) {
    
}
