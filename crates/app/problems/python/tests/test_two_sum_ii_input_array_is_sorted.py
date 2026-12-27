# Tests for two_sum_ii_input_array_is_sorted.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from two_sum_ii_input_array_is_sorted import two_sum


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(two_sum([2, 7, 11, 15], 9)) == [1, 2]


def test_first_and_last():
    assert plain(two_sum([2, 3, 4], 6)) == [1, 3]


def test_negative_numbers():
    assert plain(two_sum([-1, 0], -1)) == [1, 2]


def test_same_number_twice():
    assert plain(two_sum([1, 3, 3, 8], 6)) == [2, 3]


def test_at_the_end():
    assert plain(two_sum([1, 2, 3, 4, 100], 104)) == [4, 5]


def test_long_list():
    assert plain(two_sum(list(range(50_000)) + [200_000, 300_000], 500_000)) == [50_001, 50_002]


def test_two_zeros():
    assert plain(two_sum([0, 0, 3, 4], 0)) == [1, 2]


def test_on_both_sides_of_zero():
    assert plain(two_sum([-5, -3, 0, 2, 9], 6)) == [2, 5]


def test_in_the_middle():
    assert plain(two_sum([1, 2, 6, 7, 20], 13)) == [3, 4]


def test_half_of_the_target_is_there_once():
    assert plain(two_sum([1, 5, 9], 10)) == [1, 3]


def test_two_equal_numbers_at_the_end():
    assert plain(two_sum([1, 2, 8, 8], 16)) == [3, 4]


def test_big_numbers():
    assert plain(two_sum([-1_000_000_000, 5, 7, 1_000_000_000], 0)) == [1, 4]


def test_random_1():
    assert plain(two_sum([-19, 0, 5, 23, 28], 4)) == [1, 4]


def test_random_2():
    assert plain(two_sum([-11, -10, -4, 0, 23, 24], 12)) == [1, 5]


def test_random_3():
    assert plain(two_sum([-17, 14, 25], 39)) == [2, 3]


def test_random_4():
    assert plain(two_sum([-17, -10, -4, -2, -1, 0, 2, 23], -15)) == [1, 7]


def test_random_5():
    assert plain(two_sum([-18, -11, -5, -1], -29)) == [1, 2]


def test_random_6():
    assert plain(two_sum([-19, -13, -3, 18, 20, 27], -32)) == [1, 2]


def test_random_7():
    assert plain(two_sum([-2, 4, 21, 22], 20)) == [1, 4]


def test_random_8():
    assert plain(two_sum([-19, -18, -7, -4, 7, 8, 15, 20, 27], 4)) == [4, 6]


def test_random_9():
    assert plain(two_sum([-7, 27, 30], 23)) == [1, 3]


def test_random_10():
    assert plain(two_sum([-17, 18], 1)) == [1, 2]


def test_random_11():
    assert plain(two_sum([-9, -7, 4, 10], -3)) == [2, 3]


def test_random_12():
    assert plain(two_sum([-15, 2, 5, 6], 7)) == [2, 3]


def test_random_13():
    assert plain(two_sum([-8, -7, 9, 16, 24, 24, 28, 30], 58)) == [7, 8]


def test_random_14():
    assert plain(two_sum([-17, -8, -3, 0, 1, 7, 16], -7)) == [2, 5]


def test_random_15():
    assert plain(two_sum([-3, 4, 26], 30)) == [2, 3]


def test_random_16():
    assert plain(two_sum([-20, -19, -1, 4, 21, 23], 27)) == [4, 6]


def test_random_17():
    assert plain(two_sum([-19, 10, 14, 22, 23, 27, 27, 28], 42)) == [3, 8]


def test_random_18():
    assert plain(two_sum([-18, -12, -3, 25, 26], 23)) == [3, 5]


def test_random_19():
    assert plain(two_sum([-14, -3, -2, 3, 10, 11, 28], 13)) == [4, 5]


def test_random_20():
    assert plain(two_sum([13, 22, 28], 41)) == [1, 3]


def test_random_21():
    assert plain(two_sum([-15, 8, 9], -7)) == [1, 2]


def test_random_22():
    assert plain(two_sum([-20, -16, -11, -10, 9, 16, 17, 21], 37)) == [6, 8]


def test_random_23():
    assert plain(two_sum([0, 17], 17)) == [1, 2]


def test_random_24():
    assert plain(two_sum([-17, -15, -11, -4, 0, 27, 28, 28], -28)) == [1, 3]


def test_random_25():
    assert plain(two_sum([-19, -15, -7, -4, 2, 9, 19, 21, 21], -6)) == [2, 6]


def test_every_call_starts_fresh():
    tests = [test_example, test_first_and_last, test_negative_numbers, test_same_number_twice,
             test_at_the_end, test_two_zeros, test_on_both_sides_of_zero, test_in_the_middle,
             test_half_of_the_target_is_there_once, test_two_equal_numbers_at_the_end, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
