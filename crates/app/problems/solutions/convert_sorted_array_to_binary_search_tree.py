# Convert Sorted Array to Binary Search Tree
#
# The numbers are in order and all different. Build a binary search tree from them:
# everything on a node's left is smaller, and everything on its right is bigger. For
# every node, the heights of its two sides must differ by one at most. Return the
# root. If several trees are possible, any of them is fine.
#
# https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree
# Press Cmd+B to run the tests, which are in tests/test_convert_sorted_array_to_binary_search_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(numbers):
    if not numbers: return None
    i = len(numbers) // 2
    root = TreeNode(numbers[i])
    root.left, root.right = build_tree(numbers[:i]), build_tree(numbers[i + 1:])
    return root
