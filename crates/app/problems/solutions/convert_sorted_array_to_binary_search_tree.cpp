// Convert Sorted Array to Binary Search Tree
//
// The numbers are in order and all different. Build a binary search tree from them:
// everything on a node's left is smaller, and everything on its right is bigger. For
// every node, the heights of its two sides must differ by one at most. Return the
// root. If several trees are possible, any of them is fine. Some numbers are nearly as
// big as their type allows, so mind overflow along the way. The result always fits.
//
// https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree
// Press Cmd+B to run the tests, which are in tests/test_convert_sorted_array_to_binary_search_tree.cpp.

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

TreeNode* build_part(vector<int>& numbers, int start, int end) {
    if (start == end) return nullptr;
    int middle = start + (end - start) / 2;
    return new TreeNode(numbers[middle], build_part(numbers, start, middle), build_part(numbers, middle + 1, end));
}

TreeNode* build_tree(vector<int>& numbers) {
    return build_part(numbers, 0, numbers.size());
}
