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
    t, b, l, r, out = 0, len(g) - 1, 0, len(g[0]) - 1, []
    while t <= b and l <= r:
        out += [g[t][c] for c in range(l, r + 1)]
        out += [g[i][r] for i in range(t + 1, b + 1)]
        if l < r:
            out += [g[b][c] for c in range(r - 1, l - 1, -1)]
            out += [g[i][l] for i in range(b - 1, t, -1)]
        t += 1; b -= 1; l += 1; r -= 1
    return out
