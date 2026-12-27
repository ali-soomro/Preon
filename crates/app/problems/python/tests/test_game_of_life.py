# Tests for game_of_life.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from game_of_life import next_step


def after(grid):
    next_step(grid)
    return grid


def test_example():
    assert after([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]) == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]


def test_three_make_a_fourth():
    assert after([[1, 1], [1, 0]]) == [[1, 1], [1, 1]]


def test_turning_line():
    assert after([[0, 1, 0], [0, 1, 0], [0, 1, 0]]) == [[0, 0, 0], [1, 1, 1], [0, 0, 0]]


def test_lonely():
    assert after([[1]]) == [[0]]


def test_crowded():
    assert after([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]


def test_one_row():
    assert after([[1, 1, 1, 0]]) == [[0, 1, 0, 0]]


def test_four_neighbours_are_too_many():
    assert after([[0, 1, 0], [1, 1, 1], [0, 1, 0]]) == [[1, 1, 1], [1, 0, 1], [1, 1, 1]]


def test_two_die():
    assert after([[1, 1]]) == [[0, 0]]


def test_one_column():
    assert after([[1], [1], [1]]) == [[0], [1], [0]]


def test_lying_line():
    assert after([[0, 0, 0], [1, 1, 1], [0, 0, 0]]) == [[0, 1, 0], [0, 1, 0], [0, 1, 0]]


def test_edges_dont_meet():
    assert after([[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 1]]) == [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]


def test_born_in_the_middle():
    assert after([[1, 0, 1], [0, 0, 0], [0, 1, 0]]) == [[0, 0, 0], [0, 1, 0], [0, 0, 0]]


def test_two_lines():
    assert after([[0, 0, 0, 0], [0, 1, 1, 1], [1, 1, 1, 0], [0, 0, 0, 0]]) == [[0, 0, 1, 0], [1, 0, 0, 1], [1, 0, 0, 1], [0, 1, 0, 0]]


def test_random_1():
    assert after([[0, 0, 1], [1, 0, 1], [0, 1, 1]]) == [[0, 1, 0], [0, 0, 1], [0, 1, 1]]


def test_random_2():
    assert after([[0, 1, 0, 1], [0, 0, 0, 0], [1, 1, 0, 0], [1, 1, 1, 0]]) == [[0, 0, 0, 0], [1, 1, 1, 0], [1, 0, 1, 0], [1, 0, 1, 0]]


def test_random_3():
    assert after([[0, 0], [1, 0], [0, 1], [1, 1]]) == [[0, 0], [0, 0], [0, 1], [1, 1]]


def test_random_4():
    assert after([[0, 0, 1, 0], [0, 1, 1, 1]]) == [[0, 1, 1, 1], [0, 1, 1, 1]]


def test_random_5():
    assert after([[0, 0, 1, 1]]) == [[0, 0, 0, 0]]


def test_random_6():
    assert after([[0, 0], [1, 0], [1, 0], [0, 1]]) == [[0, 0], [0, 0], [1, 1], [0, 0]]


def test_random_7():
    assert after([[1, 0, 0], [1, 1, 1], [0, 0, 0], [1, 1, 1]]) == [[1, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 0]]


def test_random_8():
    assert after([[1, 1], [1, 1], [1, 1], [0, 0]]) == [[1, 1], [0, 0], [1, 1], [0, 0]]


def test_random_9():
    assert after([[1, 0], [1, 1], [1, 0]]) == [[1, 1], [1, 1], [1, 1]]


def test_random_10():
    assert after([[1], [1], [0]]) == [[0], [0], [0]]


def test_random_11():
    assert after([[1, 0, 0, 0], [1, 1, 1, 0]]) == [[1, 0, 0, 0], [1, 1, 0, 0]]


def test_random_12():
    assert after([[1, 0], [1, 1]]) == [[1, 1], [1, 1]]


def test_random_13():
    assert after([[1, 1], [1, 1], [0, 0], [0, 1]]) == [[1, 1], [1, 1], [1, 1], [0, 0]]


def test_random_14():
    assert after([[0, 1, 0, 1, 0], [1, 1, 1, 1, 0]]) == [[1, 1, 0, 1, 0], [1, 1, 0, 1, 0]]


def test_random_15():
    assert after([[0], [1]]) == [[0], [0]]


def test_random_16():
    assert after([[0], [1], [0]]) == [[0], [0], [0]]


def test_random_17():
    assert after([[1], [1]]) == [[0], [0]]


def test_random_18():
    assert after([[1, 0], [0, 0], [1, 1], [1, 0]]) == [[0, 0], [1, 1], [1, 1], [1, 1]]


def test_random_19():
    assert after([[0, 0], [1, 1], [0, 1], [1, 1]]) == [[0, 0], [1, 1], [0, 0], [1, 1]]


def test_random_20():
    assert after([[0, 1], [1, 0]]) == [[0, 0], [0, 0]]


def test_random_21():
    assert after([[1, 0]]) == [[0, 0]]


def test_random_22():
    assert after([[0, 1, 0, 1, 1], [0, 0, 0, 1, 0]]) == [[0, 0, 1, 1, 1], [0, 0, 1, 1, 1]]


def test_random_23():
    assert after([[0, 1]]) == [[0, 0]]


def test_random_24():
    assert after([[0, 0], [0, 1], [1, 0]]) == [[0, 0], [0, 0], [0, 0]]


def test_random_25():
    assert after([[0, 0, 0, 1, 0], [1, 0, 1, 0, 0], [1, 0, 1, 0, 1]]) == [[0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]]


def test_every_call_starts_fresh():
    assert after([[1]]) == [[0]]
    assert after([[0, 0], [1, 1], [0, 1], [1, 1]]) == [[0, 0], [1, 1], [0, 0], [1, 1]]
    assert after([[1, 1, 1, 0]]) == [[0, 1, 0, 0]]
    assert after([[1, 0], [0, 0], [1, 1], [1, 0]]) == [[0, 0], [1, 1], [1, 1], [1, 1]]
    assert after([[1, 1]]) == [[0, 0]]
    assert after([[1]]) == [[0]]
    assert after([[0, 0], [1, 1], [0, 1], [1, 1]]) == [[0, 0], [1, 1], [0, 0], [1, 1]]
