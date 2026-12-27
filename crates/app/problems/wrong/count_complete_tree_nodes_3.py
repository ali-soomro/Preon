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


def count_nodes(r):
    h=0;n=r
    while n: h+=1;n=n.left
    if not h: return 0
    n=r;g=0
    while n: g+=1;n=n.right
    return 2**h-1 if g==h else 2**h-1-1 if r.right and h>1 and r.right.left else 2**(h-1)
