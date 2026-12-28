# Serialize and Deserialize Binary Tree
#
# Turn a tree into text, and turn that text back into the same tree. How the text
# looks is up to you. An empty tree is None. The values are whole numbers.
#
# https://leetcode.com/problems/serialize-and-deserialize-binary-tree
# Press Cmd+B to run the tests, which are in tests/test_serialize_and_deserialize_binary_tree.py.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def serialize(root):
    out, q = [], [root]
    for n in q:
        if n and n.val:
            out.append(str(n.val)); q += [n.left, n.right]
        else: out.append("#")
    return ",".join(out)
def deserialize(text):
    nodes = [None if x == "#" else TreeNode(int(x)) for x in text.split(",")]
    kids = iter(nodes[1:])
    for n in nodes:
        if n: n.left, n.right = next(kids, None), next(kids, None)
    return nodes[0]
