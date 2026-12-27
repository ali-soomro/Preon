# Count Complete Tree Nodes
#
# Every level of this tree is full, except perhaps the last one, which is filled from
# the left. Return the number of nodes. Can you do it without visiting every one?
#
# https://leetcode.com/problems/count-complete-tree-nodes
# Press Cmd+B to run the tests, which are in tests/test_count_complete_tree_nodes.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def count_nodes(root):
    def height(node, side):
        count = 0
        while node: count += 1; node = getattr(node, side)
        return count
    left, right = height(root, "left"), height(root, "right")
    return 2 ** left - 1 if left == right else 1 + count_nodes(root.left) + count_nodes(root.right)
