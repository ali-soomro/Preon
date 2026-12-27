# Tests for minimum_size_subarray_sum.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from minimum_size_subarray_sum import shortest_run


def test_example():
    assert shortest_run(7, [2, 3, 1, 2, 4, 3]) == 2


def test_one_is_enough():
    assert shortest_run(4, [1, 4, 4]) == 1


def test_never_enough():
    assert shortest_run(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0


def test_all_of_them():
    assert shortest_run(15, [1, 2, 3, 4, 5]) == 5


def test_more_than_the_target():
    assert shortest_run(5, [9]) == 1


def test_at_the_start():
    assert shortest_run(10, [8, 5, 1, 1, 1]) == 2


def test_only_neighbours_count():
    assert shortest_run(9, [5, 1, 1, 5]) == 4


def test_long_list():
    assert shortest_run(40_000, [1] * 40_000) == 40_000


def test_in_the_middle():
    assert shortest_run(8, [4, 5, 1, 6, 4, 3]) == 2


def test_one_number_too_small():
    assert shortest_run(4, [3]) == 0


def test_exactly_one_number():
    assert shortest_run(3, [3]) == 1


def test_one_less_than_the_target():
    assert shortest_run(7, [1, 2, 3]) == 0


def test_the_last_number_alone():
    assert shortest_run(7, [1, 1, 1, 7]) == 1


def test_a_big_one_ends_a_long_run():
    assert shortest_run(10, [1, 1, 1, 1, 1, 9]) == 2


def test_more_than_the_target_is_fine():
    assert shortest_run(15, [5, 1, 3, 5, 10, 7, 4, 9, 2, 8]) == 2


def test_random_1():
    assert shortest_run(21, [3, 7, 2]) == 0


def test_random_2():
    assert shortest_run(14, [2, 1, 9, 2, 1, 7, 1, 1]) == 4


def test_random_3():
    assert shortest_run(12, [1, 7, 6, 9, 4, 1, 7, 1, 2]) == 2


def test_random_4():
    assert shortest_run(20, [5, 8, 7, 6, 7, 1, 8, 7, 9, 4]) == 3


def test_random_5():
    assert shortest_run(10, [8, 9, 9, 3]) == 2


def test_random_6():
    assert shortest_run(24, [4, 1, 1, 8, 5]) == 0


def test_random_7():
    assert shortest_run(12, [4, 2, 5, 2, 3, 2, 4, 3, 2, 7]) == 3


def test_random_8():
    assert shortest_run(24, [9, 6, 6, 4, 9]) == 4


def test_random_9():
    assert shortest_run(19, [3, 7, 2]) == 0


def test_random_10():
    assert shortest_run(26, [6, 6, 9, 2, 5, 2, 4]) == 5


def test_random_11():
    assert shortest_run(24, [6, 7, 9, 6]) == 4


def test_random_12():
    assert shortest_run(12, [4, 5, 5, 3, 7, 2, 9]) == 3


def test_random_13():
    assert shortest_run(19, [9, 9, 3]) == 3


def test_random_14():
    assert shortest_run(19, [3, 4, 7, 9, 5, 6, 3, 4, 3]) == 3


def test_random_15():
    assert shortest_run(32, [2, 1, 3, 2, 5, 9, 5, 2, 1]) == 0


def test_random_16():
    assert shortest_run(15, [7, 9, 6, 4, 4, 4, 1, 9, 8]) == 2


def test_random_17():
    assert shortest_run(12, [5, 7, 1, 4]) == 2


def test_random_18():
    assert shortest_run(19, [4, 2, 7, 8, 3, 7, 8]) == 4


def test_random_19():
    assert shortest_run(24, [7, 8, 4, 7, 5, 4, 4, 9, 4]) == 4


def test_random_20():
    assert shortest_run(9, [3, 6, 8, 7, 2, 1, 7, 3, 3, 7, 2]) == 2


def test_random_21():
    assert shortest_run(32, [5, 5]) == 0


def test_random_22():
    assert shortest_run(5, [9, 5, 2]) == 1


def test_random_23():
    assert shortest_run(6, [2, 4, 7]) == 1


def test_random_24():
    assert shortest_run(5, [2, 3, 9, 9, 4, 1, 1, 9, 4]) == 1


def test_random_25():
    assert shortest_run(31, [6, 6, 3, 4, 8, 8, 3, 4, 6, 7]) == 6


def test_every_call_starts_fresh():
    tests = [test_example, test_one_is_enough, test_never_enough, test_all_of_them,
             test_more_than_the_target, test_at_the_start, test_only_neighbours_count,
             test_in_the_middle, test_one_number_too_small, test_exactly_one_number,
             test_one_less_than_the_target, test_the_last_number_alone, test_a_big_one_ends_a_long_run,
             test_more_than_the_target_is_fine, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
