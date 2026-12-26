# Construct Binary Tree from Inorder and Postorder Traversal
#
# Rebuild a tree from two lists of its values, which are all different. The first
# lists everything on a node's left, then the node, then everything on its right. The
# second lists the left side, the right side, and then the node. Return the root.
#
# https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(ino,post):
    pos={v:i for i,v in enumerate(ino)}
    def go(il,ir,pl,pr):
        if il>ir: return None
        v=post[pr]; i=pos[v]
        return TreeNode(v,go(il,i-1,pl,i-1),go(i+1,ir,i,pr-1))
    return go(0,len(ino)-1,0,len(post)-1)


# ---- Tests ----


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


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
    assert level_order(build_tree([9, 3, 15, 20, 7], [9, 15, 7, 20, 3])) == [3, 9, 20, None, None, 15, 7]


def test_one_node():
    assert level_order(build_tree([-1], [-1])) == [-1]


def test_only_left():
    assert level_order(build_tree([3, 2, 1], [3, 2, 1])) == [1, 2, None, 3]


def test_only_right():
    assert level_order(build_tree([1, 2, 3], [3, 2, 1])) == [1, None, 2, None, 3]


def test_more_on_the_left():
    assert level_order(build_tree([4, 2, 5, 1, 3], [4, 5, 2, 3, 1])) == [1, 2, 3, 4, 5]
