# Tests for set_matrix_zeroes.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from set_matrix_zeroes import spread_zeros


def after(grid):
    spread_zeros(grid)
    return grid


def test_example():
    assert after([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]


def test_two_zeros():
    assert after([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]) == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]


def test_one_row():
    assert after([[1, 0, 3]]) == [[0, 0, 0]]


def test_one_column():
    assert after([[1], [0]]) == [[0], [0]]


def test_in_the_corner():
    assert after([[1, 2], [3, 0]]) == [[1, 0], [0, 0]]


def test_no_zeros():
    assert after([[1, 0]]) == [[0, 0]]
    assert after([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]


def test_only_the_first_column():
    assert after([[1, 0], [1, 1]]) == [[0, 0], [1, 0]]


def test_negative_numbers():
    assert after([[-1, 2], [3, 0]]) == [[-1, 0], [0, 0]]
    assert after([[-1, 2], [3, 4]]) == [[-1, 2], [3, 4]]


def test_in_the_first_corner():
    assert after([[0, 1], [2, 3]]) == [[0, 0], [0, 3]]


def test_only_in_the_first_row():
    assert after([[1, 0, 2], [3, 4, 5], [6, 7, 8]]) == [[0, 0, 0], [3, 0, 5], [6, 0, 8]]


def test_only_in_the_first_column():
    assert after([[1, 2, 3], [0, 4, 5], [6, 7, 8]]) == [[0, 2, 3], [0, 0, 0], [0, 7, 8]]


def test_two_in_the_same_row():
    assert after([[1, 2, 3], [0, 4, 0]]) == [[0, 2, 0], [0, 0, 0]]


def test_on_the_diagonal():
    assert after([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) == [[0, 0, 0], [0, 0, 0], [0, 0, 0]]


def test_in_the_last_corner():
    assert after([[1, 2, 3], [4, 5, 6], [7, 8, 0]]) == [[1, 2, 0], [4, 5, 0], [0, 0, 0]]


def test_random_1():
    assert after([[3, 6, 0, 6, 1], [2, 1, -1, -1, 2], [2, 4, 4, 6, -1]]) == [[0, 0, 0, 0, 0], [2, 1, 0, -1, 2], [2, 4, 0, 6, -1]]


def test_random_2():
    assert after([[2, 0, 3, -1, 2]]) == [[0, 0, 0, 0, 0]]


def test_random_3():
    assert after([[6, 5], [-1, 0], [0, 1]]) == [[0, 0], [0, 0], [0, 0]]


def test_random_4():
    assert after([[3, 0, 4], [-1, -1, 2], [0, 2, -1], [3, 0, 1]]) == [[0, 0, 0], [0, 0, 2], [0, 0, 0], [0, 0, 0]]


def test_random_5():
    assert after([[6, 4, 0, 3, 5]]) == [[0, 0, 0, 0, 0]]


def test_random_6():
    assert after([[3, 0, 1], [3, 3, 5], [5, 4, 5]]) == [[0, 0, 0], [3, 0, 5], [5, 0, 5]]


def test_random_7():
    assert after([[-1, 6, 2], [-1, 1, -1], [4, 0, 6]]) == [[-1, 0, 2], [-1, 0, -1], [0, 0, 0]]


def test_random_8():
    assert after([[4, 1, 5, 3], [1, -1, 6, 0], [0, 4, -1, 1], [3, 1, -1, 1]]) == [[0, 1, 5, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 1, -1, 0]]


def test_random_9():
    assert after([[3, 4, 1, 0], [-1, 6, 3, 0], [1, 3, 0, 0], [-1, 4, 5, 3]]) == [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [-1, 4, 0, 0]]


def test_random_10():
    assert after([[4, 1, 0, 3], [3, 3, 5, 0]]) == [[0, 0, 0, 0], [0, 0, 0, 0]]


def test_random_11():
    assert after([[3, 5, 6, 0, 5], [1, 1, 6, 4, 3]]) == [[0, 0, 0, 0, 0], [1, 1, 6, 0, 3]]


def test_random_12():
    assert after([[0, 4], [1, 2], [-1, 4]]) == [[0, 0], [0, 2], [0, 4]]


def test_random_13():
    assert after([[1, 5, 2, 0, 2], [-1, 2, -1, 0, 4]]) == [[0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]


def test_random_14():
    assert after([[6, 3, -1, 6], [0, 2, 2, 0]]) == [[0, 3, -1, 0], [0, 0, 0, 0]]


def test_random_15():
    assert after([[2, 1, 0], [-1, -1, 3], [5, -1, 1]]) == [[0, 0, 0], [-1, -1, 0], [5, -1, 0]]


def test_random_16():
    assert after([[1, -1, 4], [3, 0, 0]]) == [[1, 0, 0], [0, 0, 0]]


def test_random_17():
    assert after([[4], [5], [4], [0]]) == [[0], [0], [0], [0]]


def test_random_18():
    assert after([[5], [3], [0], [4]]) == [[0], [0], [0], [0]]


def test_random_19():
    assert after([[6, -1], [0, 6]]) == [[0, -1], [0, 0]]


def test_random_20():
    assert after([[5, 3], [3, 0], [-1, -1], [6, 0]]) == [[5, 0], [0, 0], [-1, 0], [0, 0]]


def test_random_21():
    assert after([[3, 0, 4, -1], [4, 0, 5, 0], [5, 5, 1, 4], [-1, 1, 0, -1]]) == [[0, 0, 0, 0], [0, 0, 0, 0], [5, 0, 0, 0], [0, 0, 0, 0]]


def test_random_22():
    assert after([[3, 5, 0, 0, 3], [5, -1, 6, 5, 0]]) == [[0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]


def test_random_23():
    assert after([[3, -1, 3], [0, 6, -1], [2, 6, 1]]) == [[0, -1, 3], [0, 0, 0], [0, 6, 1]]


def test_random_24():
    assert after([[5, 0], [5, 1], [5, 5]]) == [[0, 0], [5, 0], [5, 0]]


def test_random_25():
    assert after([[2], [0], [0]]) == [[0], [0], [0]]


def test_every_call_starts_fresh():
    tests = [test_example, test_two_zeros, test_one_row, test_one_column, test_in_the_corner,
             test_no_zeros, test_only_the_first_column, test_negative_numbers, test_in_the_first_corner,
             test_only_in_the_first_row, test_only_in_the_first_column, test_two_in_the_same_row,
             test_on_the_diagonal, test_in_the_last_corner, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
