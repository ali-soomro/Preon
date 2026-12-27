// Binary Search Tree Iterator
//
// Go through a binary search tree from the smallest value to the biggest, one at a
// time. next returns the next value, and has_next returns true if there is one. next
// is only used when there is. Try it without putting all the values in a list first.
//
// https://leetcode.com/problems/binary-search-tree-iterator
// Press Cmd+B to run the tests, which are in tests/test_binary_search_tree_iterator.cpp.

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

class InOrder {
public:
    InOrder(TreeNode* root) { push(root); }
    int next() {
        TreeNode* node = stack.back();
        stack.pop_back();
        push(node->right);
        return node->val;
    }
    bool has_next() { return !stack.empty(); }
private:
    // The nodes that are still to come, but not what's on their right.
    vector<TreeNode*> stack;
    void push(TreeNode* node) {
        for (; node; node = node->left) stack.push_back(node);
    }
};
