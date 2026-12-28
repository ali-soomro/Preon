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
    if not root: return "-1"
    return f"{root.val} {serialize(root.left)} {serialize(root.right)}"
def deserialize(text):
    parts = iter(text.split())
    def go():
        v = int(next(parts))
        if v == -1: return None
        return TreeNode(v, go(), go())
    return go()
