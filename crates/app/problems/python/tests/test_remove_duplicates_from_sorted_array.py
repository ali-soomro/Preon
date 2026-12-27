# Tests for remove_duplicates_from_sorted_array.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from remove_duplicates_from_sorted_array import remove_duplicates


def after(numbers):
    count = remove_duplicates(numbers)
    assert isinstance(count, int), "return how many are left"
    assert 0 <= count <= len(numbers), "that can't be how many are left"
    return numbers[:count]


def test_example():
    assert after([1, 1, 2]) == [1, 2]


def test_several():
    assert after([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]) == [0, 1, 2, 3, 4]


def test_nothing_twice():
    assert after([1, 2, 3]) == [1, 2, 3]


def test_all_equal():
    assert after([5, 5, 5, 5]) == [5]


def test_one_number():
    assert after([9]) == [9]


def test_negative_numbers():
    assert after([-3, -3, -1, 0, 0]) == [-3, -1, 0]


def test_long_list():
    assert after(sorted(list(range(30_000)) * 3)) == list(range(30_000))


def test_two_equal():
    assert after([1, 1]) == [1]


def test_only_the_last_is_there_twice():
    assert after([1, 2, 3, 3]) == [1, 2, 3]


def test_only_the_first_is_there_twice():
    assert after([1, 1, 2, 3]) == [1, 2, 3]


def test_zeros_first():
    assert after([0, 0, 0, 1]) == [0, 1]


def test_far_apart():
    assert after([-1000, -1000, 0, 1000, 1000]) == [-1000, 0, 1000]


def test_random_1():
    assert after([-5, -3]) == [-5, -3]


def test_random_2():
    assert after([-5, -5, -2, -2, -2, -1, 2, 4]) == [-5, -2, -1, 2, 4]


def test_random_3():
    assert after([-5, -5, -4, -3, 0, 0, 1, 2, 3, 4, 4]) == [-5, -4, -3, 0, 1, 2, 3, 4]


def test_random_4():
    assert after([-5, -5, -4, -3, -2, -1, 1, 4]) == [-5, -4, -3, -2, -1, 1, 4]


def test_random_5():
    assert after([-3, 0, 0, 4]) == [-3, 0, 4]


def test_random_6():
    assert after([-5, -2, 0]) == [-5, -2, 0]


def test_random_7():
    assert after([-5, -5, 1, 1, 1, 1, 3, 4, 5, 5, 5]) == [-5, 1, 3, 4, 5]


def test_random_8():
    assert after([-4, 1, 5]) == [-4, 1, 5]


def test_random_9():
    assert after([-3, 0, 4]) == [-3, 0, 4]


def test_random_10():
    assert after([-3, 4]) == [-3, 4]


def test_random_11():
    assert after([-4, -2, -2, -1, -1, -1, 0, 0, 2, 3, 5]) == [-4, -2, -1, 0, 2, 3, 5]


def test_random_12():
    assert after([-5, -4, -4, -1, 2, 5, 5]) == [-5, -4, -1, 2, 5]


def test_random_13():
    assert after([-5, -3, -2, -1, 0]) == [-5, -3, -2, -1, 0]


def test_random_14():
    assert after([-5, -5, -4, -1, 0, 0]) == [-5, -4, -1, 0]


def test_random_15():
    assert after([-5, -2, -2, -1, -1, 0, 0, 4]) == [-5, -2, -1, 0, 4]


def test_random_16():
    assert after([-5, -5, 0, 0]) == [-5, 0]


def test_random_17():
    assert after([0, 1]) == [0, 1]


def test_random_18():
    assert after([0, 0, 2, 2, 3, 4, 4, 4, 4, 5, 5]) == [0, 2, 3, 4, 5]


def test_random_19():
    assert after([-2, -1, -1, -1, 0, 2, 3, 4]) == [-2, -1, 0, 2, 3, 4]


def test_random_20():
    assert after([-3, -1, 0, 1, 2, 3, 3, 3, 4, 5]) == [-3, -1, 0, 1, 2, 3, 4, 5]


def test_random_21():
    assert after([-5, -5, -5, -2, -1, -1, -1, 2, 2]) == [-5, -2, -1, 2]


def test_random_22():
    assert after([-5, -4, -2, 1, 2, 2, 4, 4]) == [-5, -4, -2, 1, 2, 4]


def test_random_23():
    assert after([-5, -2, -2, -1, 0, 0, 3]) == [-5, -2, -1, 0, 3]


def test_random_24():
    assert after([-2, -1, 3]) == [-2, -1, 3]


def test_random_25():
    assert after([-4, -3, -3, -2, -1, 2, 2, 2, 3, 3]) == [-4, -3, -2, -1, 2, 3]


def test_every_call_starts_fresh():
    tests = [test_example, test_several, test_nothing_twice, test_all_equal, test_one_number,
             test_negative_numbers, test_two_equal, test_only_the_last_is_there_twice,
             test_only_the_first_is_there_twice, test_zeros_first, test_far_apart, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
