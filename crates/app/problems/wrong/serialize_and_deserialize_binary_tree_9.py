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


between = None

def serialize(root):
    global between
    between = ","
    return f"{root.val},{serialize(root.left)},{serialize(root.right)}" if root else "#"

def deserialize(text):
    items = iter(text.split(between))
    def build():
        item = next(items)
        return None if item == "#" else TreeNode(int(item), build(), build())
    return build()
