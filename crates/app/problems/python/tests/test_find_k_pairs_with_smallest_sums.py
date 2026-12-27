# Tests for find_k_pairs_with_smallest_sums.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from find_k_pairs_with_smallest_sums import smallest_pairs


def check(first, second, k, sums):
    pairs = [tuple(pair) for pair in smallest_pairs(list(first), list(second), k)]
    for a, b in pairs:
        assert pairs.count((a, b)) <= first.count(a) * second.count(b), f"{a} and {b} can't be paired that often"
    assert sorted(a + b for a, b in pairs) == sums


def test_example():
    check([1, 7, 11], [2, 4, 6], 3, [3, 5, 7])


def test_equal_numbers():
    check([1, 1, 2], [1, 2, 3], 2, [2, 2])


def test_fewer_than_k():
    check([1, 2], [3], 3, [4, 5])


def test_only_one():
    check([5], [6], 1, [11])


def test_negative_numbers():
    check([-5, 0], [1, 2], 3, [-4, -3, 1])


def test_from_both_lists():
    check([1, 2, 3], [1, 2, 3], 6, [2, 3, 3, 4, 4, 4])


def test_long_lists():
    check(list(range(1_500)), list(range(1_500)), 6, [0, 1, 1, 2, 2, 2])


def test_all_equal():
    check([1, 1], [1, 1], 4, [2, 2, 2, 2])


def test_one_long_list():
    check([1], [1, 2, 3, 4], 3, [2, 3, 4])


def test_the_other_long_list():
    check([1, 2, 3, 4], [1], 3, [2, 3, 4])


def test_exactly_all():
    check([1, 2], [10, 20], 4, [11, 12, 21, 22])


def test_second_list_changes_slowly():
    check([1, 100], [1, 2, 3], 4, [2, 3, 4, 101])


def test_first_list_changes_slowly():
    check([1, 2, 3], [1, 100], 4, [2, 3, 4, 101])


def test_only_negative_numbers():
    check([-3, -2], [-5, -1], 2, [-8, -7])


def test_random_1():
    check([-6, -6, -5, 4, 12], [-2, 4, 5, 7], 1, [-8])


def test_random_2():
    check([1], [-2, -1, 0, 3, 9], 3, [-1, 0, 1])


def test_random_3():
    check([-1, 1, 8, 12], [1], 6, [0, 2, 9, 13])


def test_random_4():
    check([-8, -6, 6, 10, 11], [7], 7, [-1, 1, 13, 17, 18])


def test_random_5():
    check([1], [-5, -2, 7], 5, [-4, -1, 8])


def test_random_6():
    check([1, 1, 2, 3, 5], [0, 2], 1, [1])


def test_random_7():
    check([-9, -5, 10], [-8, -5], 4, [-17, -14, -13, -10])


def test_random_8():
    check([-5, 9, 9], [-2, -2, 0, 1, 5], 1, [-7])


def test_random_9():
    check([-9, 1], [-1, 4, 7, 9], 1, [-10])


def test_random_10():
    check([1, 9], [-4, -3, 0, 4, 8], 2, [-3, -2])


def test_random_11():
    check([-7, -1, 4, 5], [-9, -2, 2, 2, 12], 6, [-16, -10, -9, -5, -5, -5])


def test_random_12():
    check([2, 12], [-1], 1, [1])


def test_random_13():
    check([2, 10], [-3, 3, 6], 5, [-1, 5, 7, 8, 13])


def test_random_14():
    check([10, 12], [-6, 2, 2, 8, 10], 5, [4, 6, 12, 12, 14])


def test_random_15():
    check([-8, -4, -1, 1, 1], [-2, 1], 2, [-10, -7])


def test_random_16():
    check([-4, 1, 2, 9, 9], [-7, -6, 0, 1, 9], 6, [-11, -10, -6, -5, -5, -4])


def test_random_17():
    check([-8, -3, 1, 8], [-1, 2], 1, [-9])


def test_random_18():
    check([-9, -4], [-9, 0, 6, 11], 1, [-18])


def test_random_19():
    check([-4, 8], [8], 2, [4, 16])


def test_random_20():
    check([-1, 0, 1, 5], [-8, -3], 2, [-9, -8])


def test_random_21():
    check([-9, 9, 10], [11], 1, [2])


def test_random_22():
    check([1], [-9, -7, -6, -1, 1], 7, [-8, -6, -5, 0, 2])


def test_random_23():
    check([2, 2], [-4, 4, 11], 2, [-2, -2])


def test_random_24():
    check([-6, 0, 4, 8], [-9, 3], 6, [-15, -9, -5, -3, -1, 3])


def test_random_25():
    check([5, 7, 8], [-8, 11], 3, [-3, -1, 0])


def test_every_call_starts_fresh():
    tests = [test_example, test_equal_numbers, test_fewer_than_k, test_only_one, test_negative_numbers,
             test_from_both_lists, test_long_lists, test_all_equal, test_one_long_list,
             test_the_other_long_list, test_exactly_all, test_second_list_changes_slowly,
             test_first_list_changes_slowly, test_only_negative_numbers, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
