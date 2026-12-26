# Construct Binary Tree from Preorder and Inorder Traversal
#
# Both lists have the values of the same tree, which are all different. preorder lists
# each node, then its left side, then its right side. inorder lists each node's left
# side, then the node, then its right side. Rebuild the tree and return its root.
#
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(preorder, inorder):
    root = TreeNode(preorder[0])
    stack, j = [root], 0
    for v in preorder[1:]:
        node, new = stack[-1], TreeNode(v)
        if node.val != inorder[j]:
            node.left = new
        else:
            while stack and stack[-1].val == inorder[j]:
                node = stack.pop()
                j += 1
            node.right = new
        stack.append(new)
    return root


# ---- Tests ----


def level_order(root):
    """The opposite of tree(...)."""
    found, waiting = [], [root]
    for node in waiting:
        found.append(node.val if node else None)
        if node:
            waiting += [node.left, node.right]
    while found and found[-1] is None:
        found.pop()
    return found


def test_example():
    assert level_order(build([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == [3, 9, 20, None, None, 15, 7]


def test_one_node():
    assert level_order(build([-1], [-1])) == [-1]


def test_only_left():
    assert level_order(build([1, 2, 3], [3, 2, 1])) == [1, 2, None, 3]


def test_only_right():
    assert level_order(build([1, 2, 3], [1, 2, 3])) == [1, None, 2, None, 3]


def test_seven_nodes():
    assert level_order(build([1, 2, 4, 5, 3, 6, 7], [4, 2, 5, 1, 6, 3, 7])) == [1, 2, 3, 4, 5, 6, 7]
