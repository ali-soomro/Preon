// Sum Root to Leaf Numbers
//
// Every node holds one digit. Each way from the root down to a leaf spells a number:
// 1, 2 and 3 on the way make 123. Return the sum of all these numbers. Some numbers
// are nearly as big as their type allows, so mind overflow along the way. The result
// always fits.
//
// https://leetcode.com/problems/sum-root-to-leaf-numbers
// Press Cmd+B to run the tests, which are in tests/test_sum_root_to_leaf_numbers.cpp.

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

int total(TreeNode* node, int number) {
    if (!node) return 0;
    number = number * 10 + node->val;
    if (!node->left && !node->right) return number;
    return total(node->left, number) + total(node->right, number);
}

int sum_numbers(TreeNode* root) {
    return total(root, 0);
}
