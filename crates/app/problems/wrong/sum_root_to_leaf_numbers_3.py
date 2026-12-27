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


def sum_numbers(r,c=0):
    if not r: return 0
    c=c*10+r.val
    if not r.left: return c
    return sum_numbers(r.left,c)+sum_numbers(r.right,c)
