# Tests for house_robber.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from house_robber import best_loot


def test_example():
    assert best_loot([1, 2, 3, 1]) == 4


def test_five_houses():
    assert best_loot([2, 7, 9, 3, 1]) == 12


def test_one_house():
    assert best_loot([5]) == 5


def test_two_houses():
    assert best_loot([2, 1]) == 2


def test_two_in_between():
    assert best_loot([2, 1, 1, 2]) == 4


def test_nothing_there():
    assert best_loot([0, 0]) == 0


def test_long_street():
    assert best_loot([1] * 60) == 30


def test_the_richest_isnt_best():
    assert best_loot([4, 5, 4]) == 8


def test_three_houses():
    assert best_loot([1, 9, 1]) == 9


def test_first_and_last():
    assert best_loot([9, 1, 1, 9]) == 18


def test_three_in_between():
    assert best_loot([8, 1, 1, 1, 8]) == 17


def test_equal_houses():
    assert best_loot([5, 5, 5]) == 10


def test_different_gaps():
    assert best_loot([6, 1, 1, 6, 1, 6]) == 18


def test_random_1():
    assert best_loot([17, 10]) == 17


def test_random_2():
    assert best_loot([6, 16, 14, 9, 20, 3, 17, 6]) == 57


def test_random_3():
    assert best_loot([19, 16, 1, 17, 1, 20, 5, 16, 7]) == 72


def test_random_4():
    assert best_loot([3, 2]) == 3


def test_random_5():
    assert best_loot([4, 3, 20, 19]) == 24


def test_random_6():
    assert best_loot([11, 2, 17, 14, 12]) == 40


def test_random_7():
    assert best_loot([1, 6, 6, 16, 4, 18, 10, 2, 17]) == 57


def test_random_8():
    assert best_loot([1, 1, 16, 17, 11, 18]) == 36


def test_random_9():
    assert best_loot([14, 1]) == 14


def test_random_10():
    assert best_loot([4, 17]) == 17


def test_random_11():
    assert best_loot([5, 17]) == 17


def test_random_12():
    assert best_loot([4, 11, 4]) == 11


def test_random_13():
    assert best_loot([12, 7, 1, 0, 2, 19, 18]) == 33


def test_random_14():
    assert best_loot([11, 9, 3, 0, 4, 13, 1, 1, 10]) == 37


def test_random_15():
    assert best_loot([2, 5, 8, 0, 8, 0, 12]) == 30


def test_random_16():
    assert best_loot([20, 2, 0, 12]) == 32


def test_random_17():
    assert best_loot([16, 17, 13, 7, 13, 12, 6, 19, 1]) == 61


def test_random_18():
    assert best_loot([8, 0, 19, 5, 9, 11, 7, 7, 20]) == 63


def test_random_19():
    assert best_loot([3, 20, 6, 12, 2, 19, 3, 12, 0]) == 63


def test_random_20():
    assert best_loot([2, 0, 16]) == 18


def test_random_21():
    assert best_loot([2, 18, 0, 12, 3]) == 30


def test_random_22():
    assert best_loot([8, 11, 19, 1, 0, 5, 16]) == 43


def test_random_23():
    assert best_loot([2, 15, 3, 8, 18]) == 33


def test_random_24():
    assert best_loot([0, 4, 20, 11, 8, 13, 1, 11, 15]) == 48


def test_random_25():
    assert best_loot([3, 10, 20, 1, 7, 16, 4, 12]) == 51


def test_every_call_starts_fresh():
    tests = [test_example, test_five_houses, test_one_house, test_two_houses, test_two_in_between,
             test_nothing_there, test_long_street, test_the_richest_isnt_best, test_three_houses,
             test_first_and_last, test_three_in_between, test_equal_houses, test_different_gaps,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
