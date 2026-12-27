// Average of Levels in Binary Tree
//
// Return the average value of each level of the tree, from top to bottom. Some numbers
// are nearly as big as their type allows, so mind overflow along the way. The result
// always fits.
//
// https://leetcode.com/problems/average-of-levels-in-binary-tree
// Press Cmd+B to run the tests, which are in tests/test_average_of_levels_in_binary_tree.cpp.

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

vector<double> averages(TreeNode* root) {
    vector<double> answer;
    vector<TreeNode*> now = {root};
    while (!now.empty()) {
        double sum = 0;
        vector<TreeNode*> next;
        for (TreeNode* node : now) {
            sum += node->val;
            for (TreeNode* child : {node->left, node->right})
                if (child) next.push_back(child);
        }
        answer.push_back(sum / now.size());
        now = next;
    }
    return answer;
}
