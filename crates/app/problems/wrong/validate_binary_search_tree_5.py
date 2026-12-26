# Validate Binary Search Tree
#
# Return True if, for every node, everything on its left is smaller and everything on
# its right is bigger. That includes nodes further down, not just the two directly
# below.
#
# https://leetcode.com/problems/validate-binary-search-tree
# Press Cmd+B to run the tests.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_search_tree(root):
    def ok(n):
        if not n: return True
        l, r = n.left, n.right
        if l and (l.val >= n.val or l.right and l.right.val >= n.val): return False
        if r and (r.val <= n.val or r.left and r.left.val <= n.val): return False
        return ok(l) and ok(r)
    return ok(root)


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


def test_example():
    assert is_search_tree(tree(2, 1, 3)) == True


def test_wrong_side():
    assert is_search_tree(tree(5, 1, 4, None, None, 3, 6)) == False


def test_wrong_further_down():
    assert is_search_tree(tree(5, 4, 6, None, None, 3, 7)) == False


def test_equal_isnt_allowed():
    assert is_search_tree(tree(2, 2)) == False


def test_deeper():
    assert is_search_tree(tree(8, 3, 10, 1, 6, None, 14, None, None, 4, 7)) == True


def test_one_node():
    assert is_search_tree(tree(1)) == True


def test_too_big_for_the_root():
    assert is_search_tree(tree(5, 3, 7, 1, 6)) == False


def test_three_levels_down():
    assert is_search_tree(tree(5, 1, None, None, 3, 2, 6)) == False


def test_equal_on_the_right():
    assert is_search_tree(tree(2, None, 2)) == False


def test_zero_is_a_limit_too():
    assert is_search_tree(tree(0, None, -1)) == False


def test_negative_root():
    assert is_search_tree(tree(-5)) == True
