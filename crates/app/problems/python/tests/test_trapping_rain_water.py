# Tests for trapping_rain_water.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from trapping_rain_water import water


def test_example():
    assert water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6


def test_one_big_gap():
    assert water([4, 2, 0, 3, 2, 5]) == 9


def test_only_up():
    assert water([1, 2, 3]) == 0


def test_nothing_there():
    assert water([]) == 0


def test_flat():
    assert water([2, 2, 2]) == 0


def test_long_wall():
    assert water([60_000] + [0] * 59_998 + [1]) == 59_998


def test_two_equal_walls():
    assert water([3, 3, 1, 5]) == 2


def test_only_down():
    assert water([3, 2, 1]) == 0


def test_one_wall():
    assert water([5]) == 0


def test_two_walls():
    assert water([5, 5]) == 0


def test_a_hill():
    assert water([1, 3, 1]) == 0


def test_smaller_walls_under_water():
    assert water([5, 1, 3, 1, 5]) == 10


def test_steps_inside():
    assert water([5, 2, 1, 2, 4]) == 7


def test_highest_in_the_middle():
    assert water([2, 0, 5, 0, 3]) == 5


def test_random_1():
    assert water([5, 7, 4, 2, 0, 3, 7, 1, 1, 5]) == 27


def test_random_2():
    assert water([7, 7, 3, 3, 3, 1, 6, 3]) == 14


def test_random_3():
    assert water([0, 5, 5, 3, 0, 4, 5, 7]) == 8


def test_random_4():
    assert water([2, 5, 4, 4]) == 0


def test_random_5():
    assert water([0, 3, 3, 5, 6]) == 0


def test_random_6():
    assert water([3, 2, 6, 1, 4, 0, 2, 3, 6]) == 21


def test_random_7():
    assert water([2, 4, 4, 4, 2, 2, 4, 4, 2, 5]) == 6


def test_random_8():
    assert water([7, 5, 0, 5, 7, 1, 4, 2, 4, 4, 4, 5]) == 22


def test_random_9():
    assert water([6, 2, 7, 4, 1]) == 4


def test_random_10():
    assert water([4, 7, 5, 1, 0, 2, 5, 6, 3]) == 17


def test_random_11():
    assert water([0, 6, 6, 4, 1, 4, 5, 1, 7, 7, 0]) == 15


def test_random_12():
    assert water([0, 5, 6, 5, 7, 3, 3, 1, 7]) == 15


def test_random_13():
    assert water([6, 5, 4, 7, 0, 3, 1]) == 6


def test_random_14():
    assert water([7, 5, 6, 0]) == 1


def test_random_15():
    assert water([1, 0, 7, 1, 6, 2]) == 6


def test_random_16():
    assert water([4, 0, 1, 6, 3, 5, 2, 2, 4, 0, 4]) == 17


def test_random_17():
    assert water([1, 5, 7, 6, 6, 1, 1, 5, 7]) == 16


def test_random_18():
    assert water([1, 6, 2, 5, 2, 0, 4, 7, 0, 1, 3]) == 22


def test_random_19():
    assert water([5, 4, 1, 2]) == 1


def test_random_20():
    assert water([2, 7, 6, 3, 2, 1, 3]) == 3


def test_random_21():
    assert water([3, 1, 2, 6, 5, 4, 2, 0, 3, 3]) == 7


def test_random_22():
    assert water([6, 0, 1, 2]) == 3


def test_random_23():
    assert water([7, 7, 6, 4, 0, 0]) == 0


def test_random_24():
    assert water([0, 3, 5, 5, 3, 1, 1, 2]) == 2


def test_random_25():
    assert water([7, 2, 2, 7, 4, 1]) == 10


def test_every_call_starts_fresh():
    tests = [test_example, test_one_big_gap, test_only_up, test_nothing_there, test_flat,
             test_two_equal_walls, test_only_down, test_one_wall, test_two_walls, test_a_hill,
             test_smaller_walls_under_water, test_steps_inside, test_highest_in_the_middle,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
