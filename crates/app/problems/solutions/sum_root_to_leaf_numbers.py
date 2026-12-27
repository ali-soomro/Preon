# Sum Root to Leaf Numbers
#
# Every node holds one digit. Each way from the root down to a leaf spells a number:
# 1, 2 and 3 on the way make 123. Return the sum of all these numbers.
#
# https://leetcode.com/problems/sum-root-to-leaf-numbers
# Press Cmd+B to run the tests, which are in tests/test_sum_root_to_leaf_numbers.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def sum_numbers(root):
    def total(node, number):
        if not node: return 0
        number = number * 10 + node.val
        return total(node.left, number) + total(node.right, number) if node.left or node.right else number
    return total(root, 0)
