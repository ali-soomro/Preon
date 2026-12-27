# Tests for rotting_oranges.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from rotting_oranges import minutes


def test_example():
    assert minutes([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4


def test_out_of_reach():
    assert minutes([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1


def test_none_fresh():
    assert minutes([[0, 2]]) == 0


def test_no_oranges():
    assert minutes([[0]]) == 0


def test_from_two_sides():
    assert minutes([[2, 1, 1, 1, 2]]) == 2


def test_only_fresh():
    assert minutes([[1]]) == -1


def test_upwards():
    assert minutes([[1], [2]]) == 1


def test_all_rotten():
    assert minutes([[2, 2], [2, 2]]) == 0


def test_from_the_middle():
    assert minutes([[1, 1, 1], [1, 2, 1], [1, 1, 1]]) == 2


def test_around_a_wall():
    assert minutes([[2, 0, 1], [1, 0, 1], [1, 1, 1]]) == 6


def test_corners_dont_touch():
    assert minutes([[2, 0], [0, 1]]) == -1


def test_random_1():
    assert minutes([[2, 1, 1, 1, 0]]) == 3


def test_random_2():
    assert minutes([[1, 1, 1, 1, 2], [1, 1, 1, 1, 2], [2, 1, 2, 1, 1]]) == 3


def test_random_3():
    assert minutes([[1, 1, 1, 1], [0, 2, 1, 1], [1, 1, 2, 0]]) == 3


def test_random_4():
    assert minutes([[1], [1]]) == -1


def test_random_5():
    assert minutes([[0, 1, 1, 1, 1], [1, 1, 0, 1, 1]]) == -1


def test_random_6():
    assert minutes([[2, 0, 1, 1, 1], [2, 1, 1, 1, 1], [0, 1, 1, 1, 2], [2, 2, 1, 1, 1]]) == 3


def test_random_7():
    assert minutes([[1, 1], [0, 1], [1, 1], [2, 1], [2, 1]]) == 5


def test_random_8():
    assert minutes([[2, 1], [1, 2], [1, 1]]) == 2


def test_random_9():
    assert minutes([[1], [1], [1]]) == -1


def test_random_10():
    assert minutes([[1, 1, 2], [2, 1, 1]]) == 1


def test_random_11():
    assert minutes([[1, 1], [1, 1]]) == -1


def test_random_12():
    assert minutes([[1, 1, 1, 1]]) == -1


def test_random_13():
    assert minutes([[1, 2, 0, 1], [0, 0, 0, 2], [1, 1, 1, 1]]) == 4


def test_random_14():
    assert minutes([[1, 2]]) == 1


def test_random_15():
    assert minutes([[2, 1, 1], [2, 2, 0]]) == 2


def test_random_16():
    assert minutes([[1, 1, 1, 1, 0], [2, 1, 1, 1, 0]]) == 4


def test_random_17():
    assert minutes([[1, 2, 1], [2, 1, 1]]) == 2


def test_random_18():
    assert minutes([[1, 1, 2], [1, 1, 2], [0, 1, 1], [1, 1, 1]]) == 4


def test_random_19():
    assert minutes([[1, 2, 0], [2, 1, 1]]) == 2


def test_random_20():
    assert minutes([[2, 0], [0, 0], [1, 1], [2, 1]]) == 2


def test_random_21():
    assert minutes([[0, 1, 1, 0], [1, 0, 1, 1], [1, 2, 2, 1], [1, 1, 2, 1]]) == 3


def test_random_22():
    assert minutes([[1, 1, 1], [0, 1, 1], [1, 1, 1], [2, 2, 1]]) == 4


def test_random_23():
    assert minutes([[2]]) == 0


def test_random_24():
    assert minutes([[1, 1, 1], [1, 0, 1], [1, 1, 1], [2, 0, 1]]) == 5


def test_random_25():
    assert minutes([[1, 2, 2, 1]]) == 1


def test_every_call_starts_fresh():
    tests = [test_example, test_out_of_reach, test_none_fresh, test_no_oranges, test_from_two_sides,
             test_only_fresh, test_upwards, test_all_rotten, test_from_the_middle, test_around_a_wall,
             test_corners_dont_touch, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
