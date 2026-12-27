# Tests for triangle.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from triangle import smallest_path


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


def test_always_left():
    assert smallest_path([[1], [1, 9], [1, 9, 9]]) == 3


def test_always_right():
    assert smallest_path([[1], [9, 1], [9, 9, 1]]) == 3


def test_no_jumps():
    assert smallest_path([[1], [1, 9], [9, 9, 1]]) == 11


def test_only_negative_numbers():
    assert smallest_path([[-1], [-2, -3], [-9, -4, -5]]) == -12


def test_a_big_number_first():
    assert smallest_path([[5], [9, 1], [-20, 7, 7]]) == -6


def test_random_1():
    assert smallest_path([[2], [9, 6], [-4, -5, -4], [4, -1, 3, 5], [8, 0, 7, -5, 9]]) == 1


def test_random_2():
    assert smallest_path([[5], [-2, -2], [-3, 9, 2], [6, -4, -4, -1], [-4, 4, 5, 0, 7]]) == 0


def test_random_3():
    assert smallest_path([[-5], [7, 4], [5, 5, 2], [3, -1, 1, -2], [-1, 0, 7, 5, -3]]) == -4


def test_random_4():
    assert smallest_path([[-5], [7, 3], [7, 9, -1], [1, -5, -5, 5], [-4, 6, -4, -5, 2]]) == -13


def test_random_5():
    assert smallest_path([[6], [-5, -2], [0, -5, 6]]) == -4


def test_random_6():
    assert smallest_path([[4], [-1, -5], [-4, -1, -3], [-3, 0, 3, 2]]) == -4


def test_random_7():
    assert smallest_path([[9], [0, 9], [3, 7, -3]]) == 12


def test_random_8():
    assert smallest_path([[6], [3, -2], [1, 1, 2], [2, -3, 7, 6]]) == 2


def test_random_9():
    assert smallest_path([[3], [0, 3], [-3, 5, 3]]) == 0


def test_random_10():
    assert smallest_path([[8], [-1, 4], [7, 8, -1], [-3, -2, 8, 5], [7, 5, 6, 6, 6]]) == 16


def test_random_11():
    assert smallest_path([[2], [-1, 4], [8, -3, 9], [5, 5, -4, 3]]) == -6


def test_random_12():
    assert smallest_path([[-1], [5, 7], [5, 2, 8], [4, -1, 9, 7]]) == 5


def test_random_13():
    assert smallest_path([[2], [6, 4], [4, 7, 5], [9, -4, 6, -1], [3, 8, -3, 1, 8]]) == 5


def test_random_14():
    assert smallest_path([[-4], [7, 0], [9, 2, -2]]) == -6


def test_random_15():
    assert smallest_path([[-5], [2, 9], [9, -4, 8], [-5, -1, 7, 8]]) == -8


def test_random_16():
    assert smallest_path([[1], [3, -1], [6, -4, 9], [1, -4, 4, 6]]) == -8


def test_random_17():
    assert smallest_path([[7], [-5, -5], [-5, -5, 5]]) == -3


def test_random_18():
    assert smallest_path([[8], [-4, -4], [-1, 3, -2]]) == 2


def test_random_19():
    assert smallest_path([[5], [-1, 6]]) == 4


def test_random_20():
    assert smallest_path([[-1], [-5, 2]]) == -6


def test_random_21():
    assert smallest_path([[-2], [-4, -5], [9, -5, -5], [-4, 3, 7, 8], [5, 5, -1, -5, -1]]) == -10


def test_random_22():
    assert smallest_path([[6], [1, -5], [1, 4, -5], [3, -3, 3, 4], [-1, 5, 3, 0, 0]]) == -1


def test_random_23():
    assert smallest_path([[1], [2, 9], [4, 6, 0], [-4, 0, 7, -1]]) == 3


def test_random_24():
    assert smallest_path([[6], [1, -4]]) == 2


def test_random_25():
    assert smallest_path([[-1], [6, 1]]) == 0


def test_every_call_starts_fresh():
    tests = [test_example, test_one_row, test_the_smaller_step_isnt_best, test_negative_numbers,
             test_two_rows, test_not_the_smallest_of_each_row, test_never_back_to_the_left,
             test_always_left, test_always_right, test_no_jumps, test_only_negative_numbers,
             test_a_big_number_first, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
