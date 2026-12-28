# Tests for container_with_most_water.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from container_with_most_water import most_water


def test_example():
    assert most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_two_walls():
    assert most_water([1, 1]) == 1


def test_not_the_highest():
    assert most_water([1, 2, 4, 3]) == 4


def test_far_apart():
    assert most_water([4, 3, 2, 1, 4]) == 16


def test_long_row():
    assert most_water([1] * 60_000) == 59_999


def test_both_walls_inside():
    assert most_water([1, 9, 8, 1]) == 8


def test_two_different_walls():
    assert most_water([2, 9]) == 2


def test_one_has_no_height():
    assert most_water([0, 5]) == 0


def test_rising():
    assert most_water([1, 2, 3, 4, 5]) == 6


def test_falling():
    assert most_water([5, 4, 3, 2, 1]) == 6


def test_high_ones_next_to_each_other():
    assert most_water([1, 2, 50, 50, 2, 1]) == 50


def test_walls_in_between_dont_matter():
    assert most_water([3, 9, 9, 3]) == 9


def test_random_1():
    assert most_water([17, 8, 12]) == 24


def test_random_2():
    assert most_water([13, 9, 10]) == 20


def test_random_3():
    assert most_water([4, 6, 4, 13, 16, 4, 2]) == 20


def test_random_4():
    assert most_water([18, 9, 6]) == 12


def test_random_5():
    assert most_water([20, 0, 12, 9, 6]) == 27


def test_random_6():
    assert most_water([11, 19, 12, 0, 3, 2, 16, 2, 19, 6]) == 133


def test_random_7():
    assert most_water([3, 1, 9, 5, 3, 13, 0]) == 27


def test_random_8():
    assert most_water([9, 6, 19, 14, 4, 5, 5, 8, 18, 3]) == 108


def test_random_9():
    assert most_water([1, 6, 4, 14, 3, 6, 3, 9, 17, 3]) == 70


def test_random_10():
    assert most_water([9, 6, 13, 5, 0, 12, 3, 19, 2]) == 65


def test_random_11():
    assert most_water([14, 18, 14, 11, 20, 4]) == 56


def test_random_12():
    assert most_water([5, 10, 18, 3, 9, 17, 7, 18, 15, 16]) == 112


def test_random_13():
    assert most_water([14, 4]) == 4


def test_random_14():
    assert most_water([16, 13, 14]) == 28


def test_random_15():
    assert most_water([0, 4, 16, 6, 8, 20, 1, 19, 6, 6]) == 80


def test_random_16():
    assert most_water([8, 11]) == 8


def test_random_17():
    assert most_water([14, 9, 1]) == 9


def test_random_18():
    assert most_water([1, 15, 11, 5]) == 11


def test_random_19():
    assert most_water([6, 17, 12, 18, 15, 11, 9]) == 45


def test_random_20():
    assert most_water([10, 8]) == 8


def test_random_21():
    assert most_water([2, 1, 3, 9]) == 6


def test_random_22():
    assert most_water([1, 10, 2, 3, 2, 1, 11, 11, 17]) == 70


def test_random_23():
    assert most_water([7, 4, 1]) == 4


def test_random_24():
    assert most_water([9, 1, 0, 15, 15, 4, 9, 10, 10, 18]) == 90


def test_random_25():
    assert most_water([10, 2, 7]) == 14


def test_every_call_starts_fresh():
    tests = [test_example, test_two_walls, test_not_the_highest, test_far_apart, test_both_walls_inside,
             test_two_different_walls, test_one_has_no_height, test_rising, test_falling,
             test_high_ones_next_to_each_other, test_walls_in_between_dont_matter, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
