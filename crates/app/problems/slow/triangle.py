# Triangle
#
# Each row of the triangle has one number more than the one above. Go from the top to
# the bottom row. From position i you can go to position i or i + 1 of the next row.
# Return the smallest sum you can get on the way.
#
# https://leetcode.com/problems/triangle
# Press Cmd+B to run the tests.


def smallest_path(triangle):
    def best(row, i): return 0 if row == len(triangle) else triangle[row][i] + min(best(row + 1, i), best(row + 1, i + 1))
    return best(0, 0)


# ---- Tests ----


def test_example():
    assert smallest_path([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]) == 11


def test_one_row():
    assert smallest_path([[-10]]) == -10


def test_the_smaller_step_isnt_best():
    assert smallest_path([[1], [2, 3], [9, 9, 1]]) == 5


def test_negative_numbers():
    assert smallest_path([[-1], [2, 3], [1, -1, -3]]) == -1


def test_two_rows():
    assert smallest_path([[1], [5, 2]]) == 3


def test_not_the_smallest_of_each_row():
    assert smallest_path([[1], [1, 5], [5, 5, 0]]) == 6


def test_tall():
    assert smallest_path([[1] * (row + 1) for row in range(60)]) == 60


def test_never_back_to_the_left():
    assert smallest_path([[1], [9, 1], [1, 9, 9]]) == 11
