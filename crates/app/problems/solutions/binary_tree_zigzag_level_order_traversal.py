# Binary Tree Zigzag Level Order Traversal
#
# Return the values of each level as a list, from top to bottom. The first level goes
# from left to right, the next from right to left, and so on, switching every time. An
# empty tree gives an empty list.
#
# https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal
# Press Cmd+B to run the tests, which are in tests/test_binary_tree_zigzag_level_order_traversal.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def zigzag_levels(root):
    answer, now = [], [root] if root else []
    while now:
        line = [n.val for n in now]
        answer.append(line[::-1] if len(answer) % 2 else line)
        now = [c for n in now for c in (n.left, n.right) if c]
    return answer
