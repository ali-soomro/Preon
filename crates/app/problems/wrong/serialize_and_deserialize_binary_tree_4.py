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


numbers = []

def serialize(root):
    if not root: return "#"
    if root.val not in numbers: numbers.append(root.val)
    return f"{numbers.index(root.val)},{serialize(root.left)},{serialize(root.right)}"

def deserialize(text):
    items = iter(text.split(","))
    def build():
        x = next(items)
        if x == "#": return None
        node = TreeNode(numbers[int(x)]); node.left = build(); node.right = build()
        return node
    return build()
