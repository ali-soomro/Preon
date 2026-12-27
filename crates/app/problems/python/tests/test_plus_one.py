# Tests for plus_one.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from plus_one import add_one


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(add_one([1, 2, 9])) == [1, 3, 0]


def test_simple():
    assert plain(add_one([4, 3, 2, 1])) == [4, 3, 2, 2]


def test_one_more_digit():
    assert plain(add_one([9])) == [1, 0]


def test_all_nines():
    assert plain(add_one([9, 9, 9])) == [1, 0, 0, 0]


def test_zero():
    assert plain(add_one([0])) == [1]


def test_carrying_on():
    assert plain(add_one([8, 9, 9, 9])) == [9, 0, 0, 0]


def test_zeros_stay():
    assert plain(add_one([1, 0, 0])) == [1, 0, 1]


def test_nine_in_the_middle():
    assert plain(add_one([1, 9, 1])) == [1, 9, 2]


def test_nine_at_the_start():
    assert plain(add_one([9, 8])) == [9, 9]


def test_nine_before_a_carry():
    assert plain(add_one([9, 0, 9])) == [9, 1, 0]


def test_too_long_for_an_ordinary_number():
    assert plain(add_one([9] * 25)) == [1] + [0] * 25


def test_random_1():
    assert plain(add_one([1, 3, 1, 0, 9, 9, 9])) == [1, 3, 1, 1, 0, 0, 0]


def test_random_2():
    assert plain(add_one([1, 0, 8, 9])) == [1, 0, 9, 0]


def test_random_3():
    assert plain(add_one([1, 1, 1, 6, 9, 9])) == [1, 1, 1, 7, 0, 0]


def test_random_4():
    assert plain(add_one([1, 9, 9])) == [2, 0, 0]


def test_random_5():
    assert plain(add_one([3, 9, 6, 8, 1, 9])) == [3, 9, 6, 8, 2, 0]


def test_random_6():
    assert plain(add_one([4, 4])) == [4, 5]


def test_random_7():
    assert plain(add_one([9, 5])) == [9, 6]


def test_random_8():
    assert plain(add_one([3, 8, 9, 9])) == [3, 9, 0, 0]


def test_random_9():
    assert plain(add_one([3, 1, 9])) == [3, 2, 0]


def test_random_10():
    assert plain(add_one([2, 9, 9])) == [3, 0, 0]


def test_random_11():
    assert plain(add_one([7, 8, 1, 0, 9, 9])) == [7, 8, 1, 1, 0, 0]


def test_random_12():
    assert plain(add_one([5, 7, 7])) == [5, 7, 8]


def test_random_13():
    assert plain(add_one([3, 2, 2, 2, 9, 9, 9])) == [3, 2, 2, 3, 0, 0, 0]


def test_random_14():
    assert plain(add_one([4, 1, 9, 9, 9])) == [4, 2, 0, 0, 0]


def test_random_15():
    assert plain(add_one([9, 0, 9, 9, 9])) == [9, 1, 0, 0, 0]


def test_random_16():
    assert plain(add_one([6, 6, 9])) == [6, 7, 0]


def test_random_17():
    assert plain(add_one([8, 5, 1, 3, 9, 9, 9])) == [8, 5, 1, 4, 0, 0, 0]


def test_random_18():
    assert plain(add_one([9, 4, 4, 1, 0, 9, 9, 9])) == [9, 4, 4, 1, 1, 0, 0, 0]


def test_random_19():
    assert plain(add_one([5, 0, 2, 1, 9])) == [5, 0, 2, 2, 0]


def test_random_20():
    assert plain(add_one([9, 5, 7, 6])) == [9, 5, 7, 7]


def test_random_21():
    assert plain(add_one([6, 3, 9, 9])) == [6, 4, 0, 0]


def test_random_22():
    assert plain(add_one([3, 2, 9, 9, 9])) == [3, 3, 0, 0, 0]


def test_random_23():
    assert plain(add_one([5, 9, 9, 9])) == [6, 0, 0, 0]


def test_random_24():
    assert plain(add_one([4, 9, 8, 9, 9, 9])) == [4, 9, 9, 0, 0, 0]


def test_random_25():
    assert plain(add_one([2, 8, 1, 7, 5, 9, 9, 9])) == [2, 8, 1, 7, 6, 0, 0, 0]


def test_every_call_starts_fresh():
    tests = [test_example, test_simple, test_one_more_digit, test_all_nines, test_zero,
             test_carrying_on, test_zeros_stay, test_nine_in_the_middle, test_nine_at_the_start,
             test_nine_before_a_carry, test_too_long_for_an_ordinary_number, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
