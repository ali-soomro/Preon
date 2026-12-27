# Tests for two_sum.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from two_sum import two_sum


def test_example():
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]


def test_not_at_the_start():
    assert sorted(two_sum([3, 2, 4], 6)) == [1, 2]


def test_same_number_twice():
    assert sorted(two_sum([3, 3], 6)) == [0, 1]


def test_negative_numbers():
    assert sorted(two_sum([-1, -2, -3, -4, -5], -8)) == [2, 4]


def test_zeros():
    assert sorted(two_sum([0, 4, 3, 0], 0)) == [0, 3]


def test_long_list():
    numbers = list(range(150_000)) + [1_000_000, 2_000_000]
    assert sorted(two_sum(numbers, 3_000_000)) == [150_000, 150_001]


def test_two_numbers():
    assert sorted(two_sum([1, 2], 3)) == [0, 1]


def test_at_both_ends():
    assert sorted(two_sum([10, 1, 2, 3, -10], 0)) == [0, 4]


def test_half_of_the_target_is_there_once():
    assert sorted(two_sum([5, 1, 9], 10)) == [1, 2]


def test_big_numbers():
    assert sorted(two_sum([1_000_000_000, 5, -1_000_000_000, 7], 0)) == [0, 2]


def test_random_1():
    assert sorted(two_sum([-11, 24, -7, -16], -18)) == [0, 2]


def test_random_2():
    assert sorted(two_sum([-12, 15, 13, 24, 28, -16, -15, -18, -24], -42)) == [7, 8]


def test_random_3():
    assert sorted(two_sum([-28, -30, 24, -22, 1, 2, -25, 29], 3)) == [4, 5]


def test_random_4():
    assert sorted(two_sum([23, -5, -22], 18)) == [0, 1]


def test_random_5():
    assert sorted(two_sum([-13, -12], -25)) == [0, 1]


def test_random_6():
    assert sorted(two_sum([-25, 18], -7)) == [0, 1]


def test_random_7():
    assert sorted(two_sum([17, -30, -12, -9, -10, 2, 9, 30], 19)) == [0, 5]


def test_random_8():
    assert sorted(two_sum([4, 16, 18], 34)) == [1, 2]


def test_random_9():
    assert sorted(two_sum([17, 28, 30, -21, 20, 4, -25], 24)) == [4, 5]


def test_random_10():
    assert sorted(two_sum([19, -6, 23, 22, 17, -15, 13], -21)) == [1, 5]


def test_random_11():
    assert sorted(two_sum([12, 20, -18], -6)) == [0, 2]


def test_random_12():
    assert sorted(two_sum([2, -22, -14, -21, -4, -2, 22, 12], -9)) == [3, 7]


def test_random_13():
    assert sorted(two_sum([29, 16, 25, -29, -28, -18, 6, -4], 41)) == [1, 2]


def test_random_14():
    assert sorted(two_sum([29, -4, 20, -5, -24, -17], -21)) == [1, 5]


def test_random_15():
    assert sorted(two_sum([-14, 17, 2, -25], -12)) == [0, 2]


def test_random_16():
    assert sorted(two_sum([-11, -26, -21, -13, -29], -55)) == [1, 4]


def test_random_17():
    assert sorted(two_sum([12, -23, 0, -19, -8, -9, 19, 13], 0)) == [3, 6]


def test_random_18():
    assert sorted(two_sum([21, -30, -16], -9)) == [0, 1]


def test_random_19():
    assert sorted(two_sum([19, -4, 8, -22, 27, 13, 14, -26, 10], 1)) == [4, 7]


def test_random_20():
    assert sorted(two_sum([-20, 20, 1, 6, -21, -12, 22], -11)) == [2, 5]


def test_random_21():
    assert sorted(two_sum([5, 4, -18], -13)) == [0, 2]


def test_random_22():
    assert sorted(two_sum([9, 4, 6, 14, 3, -20], 23)) == [0, 3]


def test_random_23():
    assert sorted(two_sum([0, 10, 6, -25, 23, -12, -20, -26], -15)) == [1, 3]


def test_random_24():
    assert sorted(two_sum([7, -1, -24], -25)) == [1, 2]


def test_random_25():
    assert sorted(two_sum([30, -19, 28, 27, 29, -12, -29, 25], -41)) == [5, 6]


def test_every_call_starts_fresh():
    tests = [test_example, test_not_at_the_start, test_same_number_twice, test_negative_numbers,
             test_zeros, test_two_numbers, test_at_both_ends, test_half_of_the_target_is_there_once,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
