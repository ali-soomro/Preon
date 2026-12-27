# Rotate Image
#
# Turn the square grid a quarter to the right, so that the first row becomes the last
# column. Change the grid itself, without returning anything. Try it without making a
# second grid.
#
# [[1, 2], [3, 4]] becomes [[3, 1], [4, 2]]
#
# https://leetcode.com/problems/rotate-image
# Press Cmd+B to run the tests, which are in tests/test_rotate_image.py.


def rotate(g):
    n=len(g)
    for i in range(n-1):
        g[0][i],g[i][n-1],g[n-1][n-1-i],g[n-1-i][0]=g[n-1-i][0],g[0][i],g[i][n-1],g[n-1][n-1-i]
