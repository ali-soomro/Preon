# Tests for kth_largest_element_in_an_array.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from kth_largest_element_in_an_array import kth_largest


def test_example():
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5


def test_equal_numbers_count():
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_one_number():
    assert kth_largest([1], 1) == 1


def test_the_smallest():
    assert kth_largest([7, 3, 9], 3) == 3


def test_negative_numbers():
    assert kth_largest([-1, -5, -3], 2) == -3


def test_all_equal():
    assert kth_largest([2, 2, 2], 2) == 2


def test_many_numbers():
    assert kth_largest([i * 7_919 % 100_003 for i in range(100_003)], 1_000) == 99_003


def test_the_biggest():
    assert kth_largest([7, 3, 9], 1) == 9


def test_biggest_is_there_twice():
    assert kth_largest([5, 9, 9, 1], 2) == 9


def test_after_two_equal_ones():
    assert kth_largest([5, 9, 9, 1], 3) == 5


def test_already_in_order():
    assert kth_largest([1, 2, 3, 4, 5], 2) == 4


def test_biggest_and_smallest_numbers():
    assert kth_largest([-2_147_483_648, 2_147_483_647], 2) == -2_147_483_648


def test_random_1():
    assert kth_largest([10, -1, 4, 13, 12, 19, 17, 9, 14], 3) == 14


def test_random_2():
    assert kth_largest([-4, 19, 0, 14, -4, 15], 5) == -4


def test_random_3():
    assert kth_largest([20, -1, 7, 14], 3) == 7


def test_random_4():
    assert kth_largest([15, 5, -3, 19, 2, 4, -8, 20, 14, 7, -3], 10) == -3


def test_random_5():
    assert kth_largest([19, 7, 2, 20, 20, 2], 6) == 2


def test_random_6():
    assert kth_largest([10, 6, -5, -6, 7, 13], 6) == -6


def test_random_7():
    assert kth_largest([1, 18, 13], 1) == 18


def test_random_8():
    assert kth_largest([-2, 8, 6, -9, 0, -6], 3) == 0


def test_random_9():
    assert kth_largest([0, -2, 7, 19, -5, 10, 0, -1, -9], 5) == 0


def test_random_10():
    assert kth_largest([15, 11, 7, 12, 14, 16, -4], 4) == 12


def test_random_11():
    assert kth_largest([-1, 3, -3, 12, 3, 1], 4) == 1


def test_random_12():
    assert kth_largest([-4, 6], 2) == -4


def test_random_13():
    assert kth_largest([12, -3, 0, 6, -8], 1) == 12


def test_random_14():
    assert kth_largest([12, -1, 20, -5, 3, 6, 6], 3) == 6


def test_random_15():
    assert kth_largest([16, -6, 10, 9, 10, -2, -1, 8, 17, -3, 7], 5) == 9


def test_random_16():
    assert kth_largest([15, -6, 16, 13, 17, 12, -6], 7) == -6


def test_random_17():
    assert kth_largest([7, 19, 0, 11, -3, 4, -9, 0], 2) == 11


def test_random_18():
    assert kth_largest([11, -4, 19, -6, -9, 12, 11, 0], 7) == -6


def test_random_19():
    assert kth_largest([-6, 14, -8, 5, 18, 17, -9], 7) == -9


def test_random_20():
    assert kth_largest([-5, 13, -9, -5, 8, 17, -2], 4) == -2


def test_random_21():
    assert kth_largest([-8, -2, 9, 19, 1, -8], 6) == -8


def test_random_22():
    assert kth_largest([16, 16, 19, 19, 1], 4) == 16


def test_random_23():
    assert kth_largest([17, 7, 14, -1, 17, 3, -5], 1) == 17


def test_random_24():
    assert kth_largest([8, 19, -8, 6, -3, 4, -5, 0, 19], 2) == 19


def test_random_25():
    assert kth_largest([-1, -6, -4, 17, 9], 3) == -1


def test_every_call_starts_fresh():
    tests = [test_example, test_equal_numbers_count, test_one_number, test_the_smallest,
             test_negative_numbers, test_all_equal, test_the_biggest, test_biggest_is_there_twice,
             test_after_two_equal_ones, test_already_in_order, test_biggest_and_smallest_numbers,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
