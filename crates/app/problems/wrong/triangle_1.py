# Triangle
#
# Each row of the triangle has one number more than the one above. Go from the top to
# the bottom row. From position i you can go to position i or i + 1 of the next row.
# Return the smallest sum you can get on the way.
#
# https://leetcode.com/problems/triangle
# Press Cmd+B to run the tests, which are in tests/test_triangle.py.


def smallest_path(triangle):
    i = total = 0
    for row in triangle:
        if i + 1 < len(row) and row[i + 1] < row[i]: i += 1
        total += row[i]
    return total
