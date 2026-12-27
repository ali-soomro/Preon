# Tests for minimum_path_sum.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from minimum_path_sum import cheapest_path


def test_example():
    assert cheapest_path([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7


def test_two_rows():
    assert cheapest_path([[1, 2, 3], [4, 5, 6]]) == 12


def test_one_number():
    assert cheapest_path([[5]]) == 5


def test_one_row():
    assert cheapest_path([[1, 2, 3]]) == 6


def test_one_column():
    assert cheapest_path([[1], [2], [3]]) == 6


def test_the_smaller_step_isnt_best():
    assert cheapest_path([[1, 2, 1], [1, 9, 1], [1, 9, 1]]) == 6


def test_big_grid():
    assert cheapest_path([[1] * 20 for _ in range(20)]) == 39


def test_only_right_and_down():
    assert cheapest_path([[1, 9, 1, 1, 1], [1, 9, 1, 9, 1], [1, 1, 1, 9, 1]]) == 15


def test_only_zeros():
    assert cheapest_path([[0, 0], [0, 0]]) == 0


def test_down_first():
    assert cheapest_path([[1, 9], [1, 1]]) == 3


def test_right_first():
    assert cheapest_path([[1, 1], [9, 1]]) == 3


def test_along_the_edge():
    assert cheapest_path([[1, 1, 1], [9, 9, 1], [9, 9, 1]]) == 5


def test_the_ends_count():
    assert cheapest_path([[7, 0], [0, 8]]) == 15


def test_no_diagonal_steps():
    assert cheapest_path([[1, 5, 9], [5, 1, 5], [9, 5, 1]]) == 13


def test_random_1():
    assert cheapest_path([[5, 6, 0], [2, 8, 8], [2, 7, 5]]) == 21


def test_random_2():
    assert cheapest_path([[2, 8], [2, 6], [4, 4]]) == 12


def test_random_3():
    assert cheapest_path([[4, 0, 4, 3], [8, 1, 1, 5]]) == 11


def test_random_4():
    assert cheapest_path([[2, 8, 8, 7], [5, 6, 9, 7]]) == 29


def test_random_5():
    assert cheapest_path([[4], [4], [2], [2], [5]]) == 17


def test_random_6():
    assert cheapest_path([[4], [3], [1]]) == 8


def test_random_7():
    assert cheapest_path([[9, 1, 7, 7], [4, 8, 6, 4]]) == 27


def test_random_8():
    assert cheapest_path([[8], [7], [7], [5]]) == 27


def test_random_9():
    assert cheapest_path([[7, 0, 8, 9], [2, 9, 9, 4], [8, 4, 1, 1]]) == 22


def test_random_10():
    assert cheapest_path([[5, 2], [6, 3], [7, 5], [4, 3], [3, 0]]) == 18


def test_random_11():
    assert cheapest_path([[9, 9, 7, 1, 2], [2, 3, 3, 8, 9], [5, 0, 2, 2, 6]]) == 24


def test_random_12():
    assert cheapest_path([[1, 2, 5, 1, 4], [6, 9, 6, 2, 7], [8, 7, 2, 3, 9], [5, 7, 2, 0, 4], [0, 8, 4, 8, 4]]) == 22


def test_random_13():
    assert cheapest_path([[5, 1], [2, 5]]) == 11


def test_random_14():
    assert cheapest_path([[0, 7], [9, 7], [5, 9]]) == 23


def test_random_15():
    assert cheapest_path([[9, 3, 0], [4, 7, 7], [7, 9, 4]]) == 23


def test_random_16():
    assert cheapest_path([[4, 5, 9, 3], [7, 3, 5, 7], [9, 1, 3, 4], [4, 0, 8, 9], [1, 5, 4, 6]]) == 28


def test_random_17():
    assert cheapest_path([[8, 5, 1, 1, 0], [8, 3, 8, 4, 6]]) == 21


def test_random_18():
    assert cheapest_path([[2, 6, 1, 5]]) == 14


def test_random_19():
    assert cheapest_path([[4]]) == 4


def test_random_20():
    assert cheapest_path([[9, 2, 3, 3, 9], [0, 9, 2, 6, 4]]) == 26


def test_random_21():
    assert cheapest_path([[5, 1, 3]]) == 9


def test_random_22():
    assert cheapest_path([[2, 2, 3, 4, 8]]) == 19


def test_random_23():
    assert cheapest_path([[0, 8], [1, 6], [0, 6], [0, 8], [5, 8]]) == 14


def test_random_24():
    assert cheapest_path([[6], [6], [4]]) == 16


def test_random_25():
    assert cheapest_path([[5, 2, 1]]) == 8


def test_every_call_starts_fresh():
    tests = [test_example, test_two_rows, test_one_number, test_one_row, test_one_column,
             test_the_smaller_step_isnt_best, test_big_grid, test_only_right_and_down, test_only_zeros,
             test_down_first, test_right_first, test_along_the_edge, test_the_ends_count,
             test_no_diagonal_steps, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
