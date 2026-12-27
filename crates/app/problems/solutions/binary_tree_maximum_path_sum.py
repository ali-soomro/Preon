# Binary Tree Maximum Path Sum
#
# A path goes from node to node along the lines of the tree, and visits each node at
# most once. It can start and end anywhere, and needn't pass the root, but it has at
# least one node. Return the biggest sum of a path.
#
# https://leetcode.com/problems/binary-tree-maximum-path-sum
# Press Cmd+B to run the tests, which are in tests/test_binary_tree_maximum_path_sum.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def best_path(root):
    best = float("-inf")
    def down(node):
        nonlocal best
        if not node: return 0
        a, b = max(0, down(node.left)), max(0, down(node.right))
        best = max(best, a + b + node.val)
        return node.val + max(a, b)
    down(root)
    return best
