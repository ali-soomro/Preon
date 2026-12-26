# Binary Tree Level Order Traversal
#
# Return the tree's values level by level, from the top down. Each level is a list,
# from left to right. An empty tree gives an empty list.
#
# https://leetcode.com/problems/binary-tree-level-order-traversal
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def levels(root):
    if not root:
        return []
    depth, waiting, out = {root.val: 0}, [root], []
    for node in waiting:
        d = depth[node.val]
        if d == len(out):
            out.append([])
        out[d].append(node.val)
        for child in (node.left, node.right):
            if child:
                depth[child.val] = d + 1
                waiting.append(child)
    return out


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


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(levels(tree(3, 9, 20, None, None, 15, 7))) == [[3], [9, 20], [15, 7]]


def test_one_node():
    assert plain(levels(tree(1))) == [[1]]


def test_empty():
    assert plain(levels(None)) == []


def test_one_side():
    assert plain(levels(tree(1, 2, None, 3))) == [[1], [2], [3]]


def test_gaps():
    assert plain(levels(tree(1, 2, 3, None, 4, None, 5))) == [[1], [2, 3], [4, 5]]


def test_equal_values_and_zero():
    assert plain(levels(tree(5, 0, 5, None, 5))) == [[5], [0, 5], [5]]
