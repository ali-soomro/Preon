# Tests for remove_duplicates_from_sorted_array_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from remove_duplicates_from_sorted_array_ii import remove_extras


def after(numbers):
    count = remove_extras(numbers)
    assert isinstance(count, int), "return how many are left"
    assert 0 <= count <= len(numbers), "that can't be how many are left"
    return numbers[:count]


def test_example():
    assert after([1, 1, 1, 2, 2, 3]) == [1, 1, 2, 2, 3]


def test_four_times():
    assert after([0, 0, 1, 1, 1, 1, 2, 3, 3]) == [0, 0, 1, 1, 2, 3, 3]


def test_all_equal():
    assert after([4, 4, 4, 4, 4]) == [4, 4]


def test_one_number():
    assert after([1]) == [1]


def test_just_two():
    assert after([6, 6]) == [6, 6]


def test_nothing_twice():
    assert after([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_three_at_the_end():
    assert after([1, 2, 3, 3, 3]) == [1, 2, 3, 3]


def test_three_of_each():
    assert after([1, 1, 1, 2, 2, 2, 3, 3, 3]) == [1, 1, 2, 2, 3, 3]


def test_two_of_each():
    assert after([1, 1, 2, 2, 3, 3]) == [1, 1, 2, 2, 3, 3]


def test_negative_numbers():
    assert after([-2, -2, -2, -1, 0, 0, 0]) == [-2, -2, -1, 0, 0]


def test_long_list():
    assert after([0] * 200 + [1] * 200) == [0, 0, 1, 1]


def test_random_1():
    assert after([0, 0, 1]) == [0, 0, 1]


def test_random_2():
    assert after([0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]) == [0, 0, 1, 1]


def test_random_3():
    assert after([0, 0, 3]) == [0, 0, 3]


def test_random_4():
    assert after([0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]) == [0, 0, 1, 1]


def test_random_5():
    assert after([0, 0, 0, 1, 1, 1, 1, 1, 1, 1]) == [0, 0, 1, 1]


def test_random_6():
    assert after([0, 0, 0, 0, 1, 1, 1, 1, 1]) == [0, 0, 1, 1]


def test_random_7():
    assert after([0, 1, 1, 2, 3, 3, 3, 3]) == [0, 1, 1, 2, 3, 3]


def test_random_8():
    assert after([0, 2, 2, 4, 4, 4, 4, 4]) == [0, 2, 2, 4, 4]


def test_random_9():
    assert after([0, 1, 2, 2, 2, 2]) == [0, 1, 2, 2]


def test_random_10():
    assert after([0, 2, 4]) == [0, 2, 4]


def test_random_11():
    assert after([1, 2, 2, 3, 3, 3, 3]) == [1, 2, 2, 3, 3]


def test_random_12():
    assert after([0, 1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4]) == [0, 1, 1, 2, 3, 3, 4, 4]


def test_random_13():
    assert after([0, 1, 1, 1, 1]) == [0, 1, 1]


def test_random_14():
    assert after([0, 0, 0, 1, 1, 2, 3, 3]) == [0, 0, 1, 1, 2, 3, 3]


def test_random_15():
    assert after([0, 0, 0, 1, 1, 1, 1, 2, 2]) == [0, 0, 1, 1, 2, 2]


def test_random_16():
    assert after([0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]) == [0, 0, 1, 1, 2, 2]


def test_random_17():
    assert after([1, 1, 2, 3, 3]) == [1, 1, 2, 3, 3]


def test_random_18():
    assert after([0, 0, 2, 3]) == [0, 0, 2, 3]


def test_random_19():
    assert after([0, 0, 0, 0, 1]) == [0, 0, 1]


def test_random_20():
    assert after([0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2]) == [0, 0, 1, 1, 2, 2]


def test_random_21():
    assert after([1, 1, 1, 1, 2, 2, 2, 2, 2]) == [1, 1, 2, 2]


def test_random_22():
    assert after([0, 0, 0, 0, 1, 3, 3, 4, 4, 4]) == [0, 0, 1, 3, 3, 4, 4]


def test_random_23():
    assert after([0, 0, 1, 2, 3, 3, 3, 3, 4]) == [0, 0, 1, 2, 3, 3, 4]


def test_random_24():
    assert after([0, 1, 1, 2, 2, 2, 2]) == [0, 1, 1, 2, 2]


def test_random_25():
    assert after([0, 0, 0, 0, 0, 1, 2, 2, 2]) == [0, 0, 1, 2, 2]


def test_every_call_starts_fresh():
    tests = [test_example, test_four_times, test_all_equal, test_one_number, test_just_two,
             test_nothing_twice, test_three_at_the_end, test_three_of_each, test_two_of_each,
             test_negative_numbers, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
