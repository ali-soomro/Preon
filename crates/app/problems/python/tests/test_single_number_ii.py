# Tests for single_number_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from single_number_ii import find_single


def test_example():
    assert find_single([2, 2, 3, 2]) == 3


def test_at_the_end():
    assert find_single([0, 1, 0, 1, 0, 1, 99]) == 99


def test_negative_numbers():
    assert find_single([-2, -2, 1, -2]) == 1


def test_negative_answer():
    assert find_single([5, 5, -7, 5]) == -7


def test_one_number():
    assert find_single([4]) == 4


def test_zero():
    assert find_single([3, 0, 3, 3]) == 0


def test_long_list():
    assert find_single(list(range(1, 20_001)) * 3 + [77_777]) == 77_777


def test_at_the_start():
    assert find_single([8, 3, 3, 3]) == 8


def test_only_the_sign_differs():
    assert find_single([4, 4, -4, 4]) == -4


def test_smallest_possible_number():
    assert find_single([1, 1, -2_147_483_648, 1]) == -2_147_483_648


def test_biggest_possible_number():
    assert find_single([-1, 2_147_483_647, -1, -1]) == 2_147_483_647


def test_one_after_the_other():
    assert find_single([5, 6, 5, 6, 9, 5, 6]) == 9


def test_random_1():
    assert find_single([9, -12, -12, -6, 9, -26, -26, -6, -6, -9, -26, -12, 9]) == -9


def test_random_2():
    assert find_single([11, 0, -19, 0, 0, -19, -19]) == 11


def test_random_3():
    assert find_single([-11, -4, -11, -18, -11, -4, -18, -15, -15, -4, -18, -3, -15]) == -3


def test_random_4():
    assert find_single([-9, 14, -21, -21, 14, -9, -10, 14, -30, -30, -9, -30, -21]) == -10


def test_random_5():
    assert find_single([-17, 10, 10, 19, 19, -19, 19, 10, -6, -17, -17, -6, -6]) == -19


def test_random_6():
    assert find_single([2, 2, 2, 19]) == 19


def test_random_7():
    assert find_single([30, 22, -6, -6, 22, 22, 30, 18, 30, -6]) == 18


def test_random_8():
    assert find_single([30, 30, -10, 30]) == -10


def test_random_9():
    assert find_single([28, 0, -4, 0, 28, 28, -4, 24, 0, 24, 24, -4, 23]) == 23


def test_random_10():
    assert find_single([21, 21, 21, 24, -10, -10, -18, -10, -18, -18]) == 24


def test_random_11():
    assert find_single([29, 18, 13, -6, 29, 29, 13, 18, 18, 13]) == -6


def test_random_12():
    assert find_single([27, 27, 2, 19, 27, 19, 19]) == 2


def test_random_13():
    assert find_single([-5, 11, -5, 11, -22, -5, 11]) == -22


def test_random_14():
    assert find_single([-13, -13, -13, -8]) == -8


def test_random_15():
    assert find_single([27, 17, 25, 25, 25, 27, 27]) == 17


def test_random_16():
    assert find_single([0, 3, 3, 0, -16, 23, 0, 3, -16, -16]) == 23


def test_random_17():
    assert find_single([-18, -24, -15, -24, -24, -15, -15]) == -18


def test_random_18():
    assert find_single([18, 7, 18, 18]) == 7


def test_random_19():
    assert find_single([-20, -20, 26, -20, 26, 16, 26]) == 16


def test_random_20():
    assert find_single([-10, -3, -4, 8, -28, -3, 8, -4, -3, -28, 8, -4, -28]) == -10


def test_random_21():
    assert find_single([0, -29, 10, 0, -29, -7, -7, 0, -7, -29]) == 10


def test_random_22():
    assert find_single([-1, -1, 8, -1]) == 8


def test_random_23():
    assert find_single([-19, 2, 26, -19, 2, 26, -1, 4, -1, 2, 26, -19, -1]) == 4


def test_random_24():
    assert find_single([-27, -27, -9, -27]) == -9


def test_random_25():
    assert find_single([-27, 30, 3, -27, -27, 11, 30, 3, 11, 11, 3, 30, -28]) == -28


def test_every_call_starts_fresh():
    tests = [test_example, test_at_the_end, test_negative_numbers, test_negative_answer,
             test_one_number, test_zero, test_at_the_start, test_only_the_sign_differs,
             test_smallest_possible_number, test_biggest_possible_number, test_one_after_the_other,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
