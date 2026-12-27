# Tests for partition_equal_subset_sum.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from partition_equal_subset_sum import can_partition


def test_example():
    assert can_partition([1, 5, 11, 5]) == True


def test_impossible():
    assert can_partition([1, 2, 3, 5]) == False


def test_two_equal():
    assert can_partition([4, 4]) == True


def test_one_number():
    assert can_partition([2]) == False


def test_even_but_impossible():
    assert can_partition([1, 1, 4]) == False


def test_biggest_first_is_wrong():
    assert can_partition([2, 2, 2, 2, 3, 3]) == True


def test_many_numbers():
    assert can_partition([100] * 99 + [98]) == False


def test_not_by_the_biggest_first():
    assert can_partition([3, 3, 2, 2, 2]) == True


def test_several_small_ones():
    assert can_partition([5, 4, 3, 2, 2, 2, 2]) == True


def test_two_different():
    assert can_partition([1, 3]) == False


def test_one_against_all():
    assert can_partition([10, 1, 2, 3, 4]) == True


def test_one_is_too_big():
    assert can_partition([20, 1, 2, 3]) == False


def test_a_number_only_counts_once():
    assert can_partition([1, 2, 5]) == False


def test_only_even_numbers():
    assert can_partition([2, 4, 4]) == False


def test_odd_count_of_equal_numbers():
    assert can_partition([4, 4, 4]) == False


def test_random_1():
    assert can_partition([15, 7, 6, 11, 6]) == False


def test_random_2():
    assert can_partition([13, 1, 13, 1]) == True


def test_random_3():
    assert can_partition([9, 3, 7]) == False


def test_random_4():
    assert can_partition([3, 11, 15, 14, 8, 11]) == False


def test_random_5():
    assert can_partition([15, 3, 8, 8, 12, 12, 2, 3]) == False


def test_random_6():
    assert can_partition([8, 4, 14, 13, 7, 14, 4]) == True


def test_random_7():
    assert can_partition([5, 7, 2, 13, 11, 6, 8, 3]) == False


def test_random_8():
    assert can_partition([7, 8, 1, 4]) == False


def test_random_9():
    assert can_partition([8, 12, 13, 15, 3]) == False


def test_random_10():
    assert can_partition([1, 7, 5, 5, 9, 10]) == False


def test_random_11():
    assert can_partition([15, 3, 2, 11, 1]) == True


def test_random_12():
    assert can_partition([3, 15, 12, 12, 12]) == True


def test_random_13():
    assert can_partition([13, 4, 5, 3, 2, 14]) == False


def test_random_14():
    assert can_partition([13, 11, 13, 1]) == False


def test_random_15():
    assert can_partition([9, 11, 13, 3, 3, 15, 9]) == False


def test_random_16():
    assert can_partition([12, 12, 15, 3, 14, 12]) == False


def test_random_17():
    assert can_partition([1, 6, 14]) == False


def test_random_18():
    assert can_partition([12, 6, 15, 14, 5]) == True


def test_random_19():
    assert can_partition([5, 10, 3, 6, 6]) == True


def test_random_20():
    assert can_partition([2, 1, 4, 4, 13, 2, 6]) == True


def test_random_21():
    assert can_partition([13, 13, 3, 7, 1, 11, 1, 3]) == True


def test_random_22():
    assert can_partition([7, 5, 5, 8, 10, 2, 13]) == True


def test_random_23():
    assert can_partition([15, 9, 15, 7, 11, 1, 6, 4]) == True


def test_random_24():
    assert can_partition([1, 3, 4, 12, 9, 9]) == True


def test_random_25():
    assert can_partition([8, 14, 6, 1, 1]) == True


def test_every_call_starts_fresh():
    tests = [test_example, test_impossible, test_two_equal, test_one_number, test_even_but_impossible,
             test_biggest_first_is_wrong, test_many_numbers, test_not_by_the_biggest_first,
             test_several_small_ones, test_two_different, test_one_against_all, test_one_is_too_big,
             test_a_number_only_counts_once, test_only_even_numbers, test_odd_count_of_equal_numbers,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
