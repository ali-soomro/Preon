# Average of Levels in Binary Tree
#
# Return the average value of each level of the tree, from top to bottom.
#
# https://leetcode.com/problems/average-of-levels-in-binary-tree
# Press Cmd+B to run the tests, which are in tests/test_average_of_levels_in_binary_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def averages(root):
    answer, now = [], [root]
    while now:
        answer.append(sum(n.val for n in now) // len(now))
        now = [c for n in now for c in (n.left, n.right) if c]
    return answer
