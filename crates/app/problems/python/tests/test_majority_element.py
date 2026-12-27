# Tests for majority_element.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from majority_element import majority


def test_example():
    assert majority([2, 2, 1, 1, 1, 2, 2]) == 2


def test_three():
    assert majority([3, 2, 3]) == 3


def test_one_number():
    assert majority([9]) == 9


def test_not_at_the_start():
    assert majority([1, 1, 5, 5, 5]) == 5


def test_negative():
    assert majority([-1, 4, -1]) == -1


def test_not_at_the_end():
    assert majority([1, 1, 2]) == 1


def test_spread_out():
    assert majority([6, 5, 6, 4, 6, 6, 5]) == 6


def test_zero_counts():
    assert majority([0, 0, 1]) == 0


def test_two_equal():
    assert majority([6, 6]) == 6


def test_all_equal():
    assert majority([5, 5, 5, 5]) == 5


def test_others_first():
    assert majority([1, 2, 3, 9, 9, 9, 9]) == 9


def test_taking_turns():
    assert majority([7, 1, 7, 2, 7]) == 7


def test_not_the_biggest():
    assert majority([100, 2, 2]) == 2


def test_big_numbers():
    assert majority([-1_000_000_000, 1_000_000_000, -1_000_000_000]) == -1_000_000_000


def test_random_1():
    assert majority([3]) == 3


def test_random_2():
    assert majority([7, 7, 3, -4, 7, 19, 7, 7]) == 7


def test_random_3():
    assert majority([0, -6, 17, -6, -6, 2, -6, 13, 5, -6, -6, -7, -6]) == -6


def test_random_4():
    assert majority([15, -7, 15, -7, 15, 15, 10, -8, 15, 15]) == 15


def test_random_5():
    assert majority([-4, 16, -4, 10, 17, -4, 2, -4, -4]) == -4


def test_random_6():
    assert majority([2, 2, 2, 2, 17, -5, 2, 5, -6]) == 2


def test_random_7():
    assert majority([19, 1, 11, 12, 1, -5, 1, 1, 1, 7, 1, 1]) == 1


def test_random_8():
    assert majority([17, 6, 17]) == 17


def test_random_9():
    assert majority([-6, 19, -6, -6, -6, 13, -6, -6, -6, -6, -6, -6, 15, 10]) == -6


def test_random_10():
    assert majority([20, 16, 16, 16, 9, 16, 20, 17, 16, 16]) == 16


def test_random_11():
    assert majority([13, 15, 13]) == 13


def test_random_12():
    assert majority([-6, -6, -6, -4, 2, 2, -6]) == -6


def test_random_13():
    assert majority([5, 5, 10, -7, 5, 6, 5, 5, 5, 0, 5, 5, 5, 17]) == 5


def test_random_14():
    assert majority([-9, -9, -9, -8, 5, 0, 19, -9, -9, -9, -6]) == -9


def test_random_15():
    assert majority([2, 14, 7, 11, 2, 2, 2, 2, 2, 2, 19]) == 2


def test_random_16():
    assert majority([-2, 4, -2, -2, 9]) == -2


def test_random_17():
    assert majority([-6, 0, 0, 0, 0]) == 0


def test_random_18():
    assert majority([4]) == 4


def test_random_19():
    assert majority([-4, 7, -5, -4, -4, -4, 8, -7, -4]) == -4


def test_random_20():
    assert majority([-6, -6, 9, -6]) == -6


def test_random_21():
    assert majority([1, -3, 1, 1, 4, 1, 1, 1, 2, 1, 20, 13]) == 1


def test_random_22():
    assert majority([15, 15, -2, 15, 15, -8, 15, -6]) == 15


def test_random_23():
    assert majority([-6, -6, 20, -6, -6, -7, 11, -6]) == -6


def test_random_24():
    assert majority([-1, 7, 7, 7]) == 7


def test_random_25():
    assert majority([10, 10]) == 10


def test_every_call_starts_fresh():
    tests = [test_example, test_three, test_one_number, test_not_at_the_start, test_negative,
             test_not_at_the_end, test_spread_out, test_zero_counts, test_two_equal, test_all_equal,
             test_others_first, test_taking_turns, test_not_the_biggest, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
