# Tests for single_number.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from single_number import find_single


def test_example():
    assert find_single([4, 1, 2, 1, 2]) == 4


def test_at_the_end():
    assert find_single([2, 2, 1]) == 1


def test_one_number():
    assert find_single([1]) == 1


def test_negative_number():
    assert find_single([5, -1, 5]) == -1


def test_zero():
    assert find_single([7, 0, 7]) == 0


def test_long_list():
    assert find_single(list(range(30_000)) + [99_999] + list(range(30_000))) == 99_999


def test_at_the_start():
    assert find_single([8, 3, 3]) == 8


def test_in_the_middle():
    assert find_single([3, 8, 3]) == 8


def test_only_the_sign_differs():
    assert find_single([4, -4, 4]) == -4


def test_smallest_possible_number():
    assert find_single([1, -2_147_483_648, 1]) == -2_147_483_648


def test_smaller_than_the_others():
    assert find_single([9, 7, 9, 2, 7]) == 2


def test_random_1():
    assert find_single([22, -29, 23, 23, 22, 0, 0]) == -29


def test_random_2():
    assert find_single([2, -1, -1]) == 2


def test_random_3():
    assert find_single([-2, -2, -20, 13, 13, -20, -23, -25, -23, -25, 24]) == 24


def test_random_4():
    assert find_single([-28, -28, -23, -14, -14, -22, -22]) == -23


def test_random_5():
    assert find_single([15, -9, 15, -9, -28]) == -28


def test_random_6():
    assert find_single([-22, 18, 18]) == -22


def test_random_7():
    assert find_single([1, -15, 1, -18, -18, 19, -15, 4, 0, 4, 19]) == 0


def test_random_8():
    assert find_single([17, -3, -3]) == 17


def test_random_9():
    assert find_single([15, 1, 1, -12, 15, 16, -12, 4, 16]) == 4


def test_random_10():
    assert find_single([0, 29, -23, 13, 0, 13, 29]) == -23


def test_random_11():
    assert find_single([11, -2, 19, 14, 14, 11, -2]) == 19


def test_random_12():
    assert find_single([14, -2, -28, 14, -28, 5, 11, 11, 29, 29, -2]) == 5


def test_random_13():
    assert find_single([-24, -11, 20, -19, -10, -24, -19, 20, -11]) == -10


def test_random_14():
    assert find_single([16, -6, -4, 9, 9, 16, -6, 28, -4]) == 28


def test_random_15():
    assert find_single([19, -5, 5, 5, 19, 29, 29, -5, 23]) == 23


def test_random_16():
    assert find_single([6, 6, -12, -12, -6]) == -6


def test_random_17():
    assert find_single([-13, 0, -28, -13, -28]) == 0


def test_random_18():
    assert find_single([-12, -28, -28, 17, -26, 17, -26]) == -12


def test_random_19():
    assert find_single([-22, 10, 10, -14, 15, 15, -22, -9, -14]) == -9


def test_random_20():
    assert find_single([25, -13, 19, -25, 25, -25, 19]) == -13


def test_random_21():
    assert find_single([-13, -7, -21, 2, 2, -13, -7]) == -21


def test_random_22():
    assert find_single([11, 5, 8, 21, 11, 8, 21, -22, 30, 30, -22]) == 5


def test_random_23():
    assert find_single([12, 13, 1, 29, 12, -16, 13, 29, -16, -30, -30]) == 1


def test_random_24():
    assert find_single([-18, 25, -18, 21, -28, 1, -8, 21, -28, 25, 1]) == -8


def test_random_25():
    assert find_single([-13, -13, -15]) == -15


def test_every_call_starts_fresh():
    tests = [test_example, test_at_the_end, test_one_number, test_negative_number, test_zero,
             test_at_the_start, test_in_the_middle, test_only_the_sign_differs,
             test_smallest_possible_number, test_smaller_than_the_others, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
