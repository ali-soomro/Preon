# Triangle
#
# Each row of the triangle has one number more than the one above. Go from the top to
# the bottom row. From position i you can go to position i or i + 1 of the next row.
# Return the smallest sum you can get on the way.
#
# https://leetcode.com/problems/triangle
# Press Cmd+B to run the tests, which are in tests/test_triangle.py.


def smallest_path(triangle):
    def best(row, i): return 0 if row == len(triangle) else triangle[row][i] + min(best(row + 1, i), best(row + 1, i + 1))
    return best(0, 0)
