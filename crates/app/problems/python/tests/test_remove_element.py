# Tests for remove_element.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from remove_element import remove_element


def after(numbers, value):
    count = remove_element(numbers, value)
    assert isinstance(count, int), "return how many are left"
    assert 0 <= count <= len(numbers), "that can't be how many are left"
    return sorted(numbers[:count])


def test_example():
    assert after([3, 2, 2, 3], 3) == [2, 2]


def test_in_between():
    assert after([0, 1, 2, 2, 3, 0, 4, 2], 2) == [0, 0, 1, 3, 4]


def test_not_there():
    assert after([1, 2], 5) == [1, 2]


def test_all_of_them():
    assert after([7, 7, 7], 7) == []


def test_at_the_end():
    assert after([4, 5], 5) == [4]


def test_empty_list():
    assert after([], 1) == []


def test_only_that_number():
    assert after([3], 3) == []


def test_one_other_number():
    assert after([3], 2) == [3]


def test_next_to_each_other():
    assert after([2, 2, 3, 2, 2, 2], 2) == [3]


def test_removing_zeros():
    assert after([0, 1, 0, 2, 0], 0) == [1, 2]


def test_at_both_ends():
    assert after([6, 1, 2, 6], 6) == [1, 2]


def test_others_stay_twice():
    assert after([5, -1, 5, 8], -1) == [5, 5, 8]


def test_random_1():
    assert after([1, 4, 4], 0) == [1, 4, 4]


def test_random_2():
    assert after([3, 4, 4, 3, 4], 1) == [3, 3, 4, 4, 4]


def test_random_3():
    assert after([0, 0, 0, 2, 0], 2) == [0, 0, 0, 0]


def test_random_4():
    assert after([2, 2, 1, 4, 3, 3], 0) == [1, 2, 2, 3, 3, 4]


def test_random_5():
    assert after([0, 4, 2, 4, 2, 3, 1, 0], 3) == [0, 0, 1, 2, 2, 4, 4]


def test_random_6():
    assert after([1, 2, 3, 3, 3, 4, 3, 2], 3) == [1, 2, 2, 4]


def test_random_7():
    assert after([0, 4, 4], 0) == [4, 4]


def test_random_8():
    assert after([0, 3, 1, 0, 2, 4], 4) == [0, 0, 1, 2, 3]


def test_random_9():
    assert after([0, 3, 2], 3) == [0, 2]


def test_random_10():
    assert after([4, 0, 0, 2], 2) == [0, 0, 4]


def test_random_11():
    assert after([1, 0, 2, 3, 2], 2) == [0, 1, 3]


def test_random_12():
    assert after([0, 1, 2], 2) == [0, 1]


def test_random_13():
    assert after([2, 0, 0, 3], 1) == [0, 0, 2, 3]


def test_random_14():
    assert after([3, 0, 2], 4) == [0, 2, 3]


def test_random_15():
    assert after([0, 2, 1, 4, 2, 0], 1) == [0, 0, 2, 2, 4]


def test_random_16():
    assert after([2, 3, 2, 3], 1) == [2, 2, 3, 3]


def test_random_17():
    assert after([1, 3, 4, 1], 4) == [1, 1, 3]


def test_random_18():
    assert after([4, 2, 3, 1, 3, 4, 3, 1], 3) == [1, 1, 2, 4, 4]


def test_random_19():
    assert after([0, 0, 1, 3, 4, 2], 3) == [0, 0, 1, 2, 4]


def test_random_20():
    assert after([2, 2, 0, 0], 3) == [0, 0, 2, 2]


def test_random_21():
    assert after([1, 2, 2, 0, 2, 1, 4, 1], 4) == [0, 1, 1, 1, 2, 2, 2]


def test_random_22():
    assert after([4, 3, 3, 3, 1, 1, 3], 1) == [3, 3, 3, 3, 4]


def test_random_23():
    assert after([1, 0, 4, 0, 2, 1, 4, 2], 1) == [0, 0, 2, 2, 4, 4]


def test_random_24():
    assert after([1, 2, 4], 3) == [1, 2, 4]


def test_random_25():
    assert after([4, 4, 0, 3, 0, 1, 0, 1, 1], 3) == [0, 0, 0, 1, 1, 1, 4, 4]


def test_every_call_starts_fresh():
    tests = [test_example, test_in_between, test_not_there, test_all_of_them, test_at_the_end,
             test_empty_list, test_only_that_number, test_one_other_number, test_next_to_each_other,
             test_removing_zeros, test_at_both_ends, test_others_stay_twice, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
