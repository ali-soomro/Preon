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
    def go(n):
        if not n: return []
        a,b=go(n.left),go(n.right); o=[]
        for i in range(max(len(a),len(b))):
            p=[x[i] for x in (a,b) if i<len(x)]; o.append(sum(p)/len(p))
        return [n.val]+o
    return go(root)
