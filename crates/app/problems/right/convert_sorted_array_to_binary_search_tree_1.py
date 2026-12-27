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


def build_tree(a):
    if not a: return None
    m=(len(a)-1)//2
    return TreeNode(a[m],build_tree(a[:m]),build_tree(a[m+1:]))
