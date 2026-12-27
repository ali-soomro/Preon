# Tests for max_points_on_a_line.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from max_points_on_a_line import most_on_a_line


def test_example():
    assert most_on_a_line([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]) == 4


def test_all_on_one():
    assert most_on_a_line([[1, 1], [2, 2], [3, 3]]) == 3


def test_one_point():
    assert most_on_a_line([[0, 0]]) == 1


def test_two_points():
    assert most_on_a_line([[0, 0], [5, 7]]) == 2


def test_straight_up():
    assert most_on_a_line([[1, 0], [1, 5], [1, 9], [2, 2]]) == 3


def test_flat():
    assert most_on_a_line([[0, 4], [3, 4], [9, 4], [1, 1]]) == 3


def test_side_by_side_lines():
    assert most_on_a_line([[0, 0], [1, 1], [0, 1], [1, 2]]) == 2


def test_nearly_on_a_line():
    assert most_on_a_line([[0, 0], [94911151, 94911150], [94911152, 94911151]]) == 2


def test_above_and_below():
    assert most_on_a_line([[1, 5], [1, 0], [1, 9]]) == 3


def test_three_points_no_line():
    assert most_on_a_line([[0, 0], [1, 0], [0, 1]]) == 2


def test_downhill():
    assert most_on_a_line([[0, 3], [1, 2], [2, 1], [5, 5], [3, 0]]) == 4


def test_different_steps_on_one_line():
    assert most_on_a_line([[0, 0], [1, 2], [3, 6], [10, 20], [1, 1]]) == 4


def test_negative_places():
    assert most_on_a_line([[-2, -4], [-1, -2], [1, 2], [0, 1]]) == 3


def test_without_the_first_point():
    assert most_on_a_line([[9, 0], [0, 0], [1, 1], [2, 2], [3, 3]]) == 4


def test_same_direction_backwards():
    assert most_on_a_line([[2, 2], [0, 0], [4, 4], [3, 9]]) == 3


def test_random_1():
    assert most_on_a_line([[1, 0], [2, 0], [2, 2], [0, 3], [0, 1], [3, 3], [0, 2], [1, 3]]) == 3


def test_random_2():
    assert most_on_a_line([[3, 3], [0, 3], [0, 0], [3, 4], [2, 4], [1, 0]]) == 2


def test_random_3():
    assert most_on_a_line([[2, 2], [2, 1], [4, 0], [3, 3], [1, 3], [3, 0], [1, 1]]) == 3


def test_random_4():
    assert most_on_a_line([[3, 4], [4, 1], [4, 4], [3, 0], [4, 3], [2, 1], [4, 5], [1, 4]]) == 4


def test_random_5():
    assert most_on_a_line([[0, 2], [1, 5], [2, 1], [4, 2], [0, 0], [2, 0], [0, 3], [1, 3]]) == 3


def test_random_6():
    assert most_on_a_line([[3, 3], [2, 2], [3, 0], [0, 3], [1, 3], [1, 0]]) == 3


def test_random_7():
    assert most_on_a_line([[1, 2], [1, 1], [1, 0], [0, 1], [0, 0], [2, 2], [0, 2]]) == 3


def test_random_8():
    assert most_on_a_line([[1, 2], [1, 3], [0, 0], [2, 1]]) == 2


def test_random_9():
    assert most_on_a_line([[0, 1], [1, 3], [3, 0], [4, 1], [2, 0], [4, 4], [0, 2]]) == 2


def test_random_10():
    assert most_on_a_line([[2, 3], [3, 0], [4, 3], [0, 2], [4, 1]]) == 2


def test_random_11():
    assert most_on_a_line([[0, 3], [2, 3], [2, 1]]) == 2


def test_random_12():
    assert most_on_a_line([[0, 0], [3, 0], [2, 0], [0, 2], [0, 1], [2, 3], [1, 0], [3, 1], [1, 3]]) == 4


def test_random_13():
    assert most_on_a_line([[0, 3], [2, 4], [0, 1], [1, 1], [1, 4], [0, 4], [3, 4]]) == 4


def test_random_14():
    assert most_on_a_line([[3, 1], [4, 1], [2, 2], [2, 3], [4, 2], [2, 1], [4, 0], [3, 2], [2, 4]]) == 4


def test_random_15():
    assert most_on_a_line([[4, 3], [4, 4], [0, 3], [4, 2], [4, 0], [1, 1], [0, 1]]) == 4


def test_random_16():
    assert most_on_a_line([[1, 3], [1, 2], [1, 0], [1, 1], [4, 4], [1, 4]]) == 5


def test_random_17():
    assert most_on_a_line([[1, 2], [5, 0], [0, 1], [2, 3], [3, 1], [1, 1], [4, 1], [1, 4], [5, 1]]) == 5


def test_random_18():
    assert most_on_a_line([[1, 2], [5, 0], [1, 0], [4, 0], [0, 0], [3, 2], [2, 5], [3, 0], [3, 3]]) == 5


def test_random_19():
    assert most_on_a_line([[1, 1], [1, 0], [5, 0], [2, 1], [4, 1], [1, 5], [1, 4], [1, 3], [0, 3]]) == 5


def test_random_20():
    assert most_on_a_line([[1, 2], [0, 2], [0, 1], [0, 3], [2, 1], [1, 1], [3, 1], [4, 1], [4, 3]]) == 5


def test_random_21():
    assert most_on_a_line([[0, 3], [3, 3], [0, 2], [1, 0], [1, 1], [2, 3], [0, 0], [3, 2], [2, 0]]) == 3


def test_random_22():
    assert most_on_a_line([[0, 0], [0, 2], [2, 0]]) == 2


def test_random_23():
    assert most_on_a_line([[1, 2], [2, 2], [1, 0], [2, 0]]) == 2


def test_random_24():
    assert most_on_a_line([[1, 4], [3, 2], [2, 0]]) == 2


def test_random_25():
    assert most_on_a_line([[1, 1], [3, 2], [0, 2], [3, 3], [1, 2], [2, 0], [3, 0], [0, 1], [0, 3]]) == 3


def test_every_call_starts_fresh():
    assert most_on_a_line([[0, 0]]) == 1
    assert most_on_a_line([[1, 3], [1, 2], [1, 0], [1, 1], [4, 4], [1, 4]]) == 5
    assert most_on_a_line([[0, 0], [5, 7]]) == 2
    assert most_on_a_line([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]) == 4
    assert most_on_a_line([[1, 1], [2, 2], [3, 3]]) == 3
    assert most_on_a_line([[0, 0]]) == 1
    assert most_on_a_line([[1, 3], [1, 2], [1, 0], [1, 1], [4, 4], [1, 4]]) == 5
