# Spiral Matrix
#
# Read the grid in a spiral, starting at the top left: along the top, down the right
# side, back along the bottom, up the left side, and so on inwards. Return the values
# in that order.
#
# [[1, 2, 3], [4, 5, 6], [7, 8, 9]] -> [1, 2, 3, 6, 9, 8, 7, 4, 5]
#
# https://leetcode.com/problems/spiral-matrix
# Press Cmd+B to run the tests, which are in tests/test_spiral_matrix.py.


def spiral(g):
    g = [list(x) for x in g]
    out = g.pop(0)
    out += [row.pop() for row in g]
    if g: out += g.pop()[::-1]
    out += [row.pop(0) for row in reversed(g) if row]
    for row in g: out += row
    return out
