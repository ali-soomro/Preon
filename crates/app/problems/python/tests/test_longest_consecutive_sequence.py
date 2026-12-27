# Tests for longest_consecutive_sequence.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from longest_consecutive_sequence import longest_run


def test_example():
    assert longest_run([100, 4, 200, 1, 3, 2]) == 4


def test_longer():
    assert longest_run([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9


def test_empty_list():
    assert longest_run([]) == 0


def test_the_same_number_twice():
    assert longest_run([1, 2, 0, 1]) == 3


def test_negative_numbers():
    assert longest_run([-2, 5, 0, -1]) == 3


def test_one_number():
    assert longest_run([9]) == 1


def test_nothing_follows():
    assert longest_run([10, 5, 1]) == 1


def test_long_list():
    assert longest_run(list(range(60_000, 0, -1))) == 60_000


def test_all_equal():
    assert longest_run([4, 4, 4]) == 1


def test_two_equally_long():
    assert longest_run([1, 2, 10, 11]) == 2


def test_the_second_run_is_longer():
    assert longest_run([1, 2, 3, 10, 11, 12, 13]) == 4


def test_through_zero():
    assert longest_run([1, -1, 0, -2, 2]) == 5


def test_every_other_number():
    assert longest_run([2, 4, 6, 8]) == 1


def test_joined_by_the_last_one():
    assert longest_run([1, 2, 4, 5, 3]) == 5


def test_big_numbers():
    assert longest_run([1_000_000_000, -1_000_000_000, 999_999_999]) == 2


def test_random_1():
    assert longest_run([0, 6, 6, 6, -4, 0]) == 1


def test_random_2():
    assert longest_run([11, 10, -2]) == 2


def test_random_3():
    assert longest_run([6, 1, -4, 5, -1]) == 2


def test_random_4():
    assert longest_run([-4, -3, 10, 3, 0, 9, -5, 4, 9, 8]) == 3


def test_random_5():
    assert longest_run([4, -1, 7, 11, 11, 0, 1, 5]) == 3


def test_random_6():
    assert longest_run([7, -3, 2, 1, -2, 8, 3, 4]) == 4


def test_random_7():
    assert longest_run([-1, 6, 3]) == 1


def test_random_8():
    assert longest_run([8, 4, 6, 0, 8, -3, 10, 10, -4]) == 2


def test_random_9():
    assert longest_run([6, -5, 3, -4]) == 2


def test_random_10():
    assert longest_run([4, 12, 0, 5, -1, 3, 8, 7, 1, 2, 1]) == 7


def test_random_11():
    assert longest_run([9, 11, 1, -5, 5, -2, 4, -1, 12, 11, 5]) == 2


def test_random_12():
    assert longest_run([-3, 1, -3, 2, 8, 10, 12, 10, 11, -2, 0]) == 3


def test_random_13():
    assert longest_run([5, 1, 3, -1, 2, 10, 2, 8, 9, 11, 8, 0]) == 5


def test_random_14():
    assert longest_run([2, 11, 9, -4, 0, -4, 6, 10, 10, 10, 0, 10]) == 3


def test_random_15():
    assert longest_run([1, 8, 4]) == 1


def test_random_16():
    assert longest_run([-2, 7, 1, 10, 4, 1, 7, -1, -1, -3, 8, 1]) == 3


def test_random_17():
    assert longest_run([5, 0, -5, -2, 6, 2, 5, -1, 1, -3]) == 6


def test_random_18():
    assert longest_run([-3, 8, 5, 2, 2, -5]) == 1


def test_random_19():
    assert longest_run([12, -5, 12, 1]) == 1


def test_random_20():
    assert longest_run([3, 10, 11, -4, 2, 4, -5, 4, 3, 1]) == 4


def test_random_21():
    assert longest_run([-3, 9, 8, 3, 10, 8, 9, 5, 4, 11]) == 4


def test_random_22():
    assert longest_run([3, 1, 8, 7, 2, 3, 9, 3, 4]) == 4


def test_random_23():
    assert longest_run([-2, -4, 9, 2, 3, -5, 11, -3, 8, 8, 8]) == 4


def test_random_24():
    assert longest_run([9, 3, 2, 11, 5, -4, 3, 6, 11, 4, -1, 2]) == 5


def test_random_25():
    assert longest_run([1, 3, -3, 4, 11, -4, 1, 9, 2, 5, 1, 4]) == 5


def test_every_call_starts_fresh():
    tests = [test_example, test_longer, test_empty_list, test_the_same_number_twice,
             test_negative_numbers, test_one_number, test_nothing_follows, test_all_equal,
             test_two_equally_long, test_the_second_run_is_longer, test_through_zero,
             test_every_other_number, test_joined_by_the_last_one, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
