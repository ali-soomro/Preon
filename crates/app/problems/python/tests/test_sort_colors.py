# Tests for sort_colors.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from sort_colors import sort_colors


def after(colors):
    sort_colors(colors)
    return colors


def test_example():
    assert after([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]


def test_one_of_each():
    assert after([2, 0, 1]) == [0, 1, 2]


def test_backwards():
    assert after([2, 2, 1, 1, 0, 0]) == [0, 0, 1, 1, 2, 2]


def test_two_colors():
    assert after([2, 0]) == [0, 2]


def test_one_missing():
    assert after([1, 0, 1, 0]) == [0, 0, 1, 1]


def test_swapped_one_counts_too():
    assert after([1, 2, 0]) == [0, 1, 2]


def test_only_the_ends_are_wrong():
    assert after([2, 1, 1, 1, 0]) == [0, 1, 1, 1, 2]


def test_no_zeros():
    assert after([2, 1, 2, 1]) == [1, 1, 2, 2]


def test_no_ones():
    assert after([2, 0, 0, 2, 0]) == [0, 0, 0, 2, 2]


def test_twos_at_the_start():
    assert after([2, 2, 2, 0]) == [0, 2, 2, 2]


def test_last_one_is_wrong():
    assert after([0, 1, 2, 0]) == [0, 0, 1, 2]


def test_random_1():
    assert after([1, 1, 0, 0, 1, 1, 1, 2, 0]) == [0, 0, 0, 1, 1, 1, 1, 1, 2]


def test_random_2():
    assert after([2, 1, 2, 0, 2, 2, 2, 0, 2, 0, 2]) == [0, 0, 0, 1, 2, 2, 2, 2, 2, 2, 2]


def test_random_3():
    assert after([0, 0, 1, 1, 0, 0, 1, 2, 0, 0]) == [0, 0, 0, 0, 0, 0, 1, 1, 1, 2]


def test_random_4():
    assert after([0, 1, 0, 2, 0, 0, 2, 2, 0, 1, 1]) == [0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2]


def test_random_5():
    assert after([2, 2, 1, 2, 0]) == [0, 1, 2, 2, 2]


def test_random_6():
    assert after([2, 2, 0, 0, 2]) == [0, 0, 2, 2, 2]


def test_random_7():
    assert after([2, 0, 2, 1]) == [0, 1, 2, 2]


def test_random_8():
    assert after([2, 0, 1, 2, 2]) == [0, 1, 2, 2, 2]


def test_random_9():
    assert after([0, 0, 1, 2, 2, 1, 2, 2, 1, 1, 1, 2]) == [0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2]


def test_random_10():
    assert after([1, 1, 1, 2, 1, 0, 0, 2, 0]) == [0, 0, 0, 1, 1, 1, 1, 2, 2]


def test_random_11():
    assert after([0, 2, 0, 0, 1]) == [0, 0, 0, 1, 2]


def test_random_12():
    assert after([0, 2, 1, 0, 1]) == [0, 0, 1, 1, 2]


def test_random_13():
    assert after([2, 0, 2, 0, 2, 1, 1, 1, 0, 1, 2]) == [0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2]


def test_random_14():
    assert after([0, 2, 0, 0, 1, 2]) == [0, 0, 0, 1, 2, 2]


def test_random_15():
    assert after([1, 1, 1, 2, 1, 1, 0]) == [0, 1, 1, 1, 1, 1, 2]


def test_random_16():
    assert after([0, 2, 2, 0, 2, 1, 0, 1, 0, 1]) == [0, 0, 0, 0, 1, 1, 1, 2, 2, 2]


def test_random_17():
    assert after([2, 1, 0, 2, 1, 1, 0, 1, 0, 2, 1]) == [0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2]


def test_random_18():
    assert after([2, 1, 1, 2, 1, 0, 1, 0, 1, 2, 0]) == [0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2]


def test_random_19():
    assert after([0, 0, 0, 2, 0, 1, 0]) == [0, 0, 0, 0, 0, 1, 2]


def test_random_20():
    assert after([0, 2, 2, 0, 0, 1]) == [0, 0, 0, 1, 2, 2]


def test_random_21():
    assert after([2, 1, 0, 0, 0, 2, 0]) == [0, 0, 0, 0, 1, 2, 2]


def test_random_22():
    assert after([1, 1, 1, 0, 2, 0, 0, 2, 1]) == [0, 0, 0, 1, 1, 1, 1, 2, 2]


def test_random_23():
    assert after([2, 1, 2, 2, 1, 2, 1]) == [1, 1, 1, 2, 2, 2, 2]


def test_random_24():
    assert after([1, 0, 1, 1]) == [0, 1, 1, 1]


def test_random_25():
    assert after([1, 0, 0, 1, 2, 2, 1, 2, 1, 2, 2, 1]) == [0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_of_each, test_backwards, test_two_colors, test_one_missing,
             test_swapped_one_counts_too, test_only_the_ends_are_wrong, test_no_zeros, test_no_ones,
             test_twos_at_the_start, test_last_one_is_wrong, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
