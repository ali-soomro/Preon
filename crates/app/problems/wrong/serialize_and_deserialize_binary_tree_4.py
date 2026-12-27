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
    pre, ino = [], []
    def go(n):
        if n:
            pre.append(n.val); go(n.left); ino.append(n.val); go(n.right)
    go(root)
    return " ".join(map(str, pre)) + "|" + " ".join(map(str, ino))
def deserialize(text):
    pre, ino = [[int(x) for x in p.split()] for p in text.split("|")]
    def build(pre, ino):
        if not pre: return None
        i = ino.index(pre[0])
        return TreeNode(pre[0], build(pre[1:i + 1], ino[:i]), build(pre[i + 1:], ino[i + 1:]))
    return build(pre, ino)
