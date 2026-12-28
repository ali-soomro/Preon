# Tests for contains_duplicate.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from contains_duplicate import has_duplicate


def test_example():
    assert has_duplicate([1, 2, 3, 1]) == True


def test_all_different():
    assert has_duplicate([1, 2, 3, 4]) == False


def test_several():
    assert has_duplicate([1, 1, 1, 3, 3]) == True


def test_not_the_first():
    assert has_duplicate([1, 2, 2]) == True


def test_apart():
    assert has_duplicate([1, 2, 3, 4, 2]) == True


def test_one_number():
    assert has_duplicate([5]) == False


def test_long_list():
    assert has_duplicate(list(range(150_000))) == False


def test_negative_isnt_the_last():
    assert has_duplicate([-1, 0, 1]) == False


def test_two_equal():
    assert has_duplicate([4, 4]) == True


def test_two_different():
    assert has_duplicate([4, 5]) == False


def test_first_and_last():
    assert has_duplicate([9, 1, 2, 3, 9]) == True


def test_opposite_signs():
    assert has_duplicate([-3, 3]) == False


def test_zero_twice():
    assert has_duplicate([0, 5, 0]) == True


def test_big_numbers():
    assert has_duplicate([1_000_000_000, -1_000_000_000, 999_999_999]) == False


def test_random_1():
    assert has_duplicate([10, -3, 32, 11, -19, 40, 12, -13, -3]) == True


def test_random_2():
    assert has_duplicate([8, -11, 8, 25]) == True


def test_random_3():
    assert has_duplicate([36, 15, 21, -10, 40, -14, 13, 10, 12]) == False


def test_random_4():
    assert has_duplicate([-17, -16, 29, 11, 36, 33, 7, -4, -17, 30]) == True


def test_random_5():
    assert has_duplicate([-1, 33, 0, 27, 35]) == False


def test_random_6():
    assert has_duplicate([3, 3, -18, 36, -17, -2]) == True


def test_random_7():
    assert has_duplicate([26, 26, 38, 0, -6, 14, 37, 21]) == True


def test_random_8():
    assert has_duplicate([34, 35, 23, 40, 20, 17, 8, 38, 3]) == False


def test_random_9():
    assert has_duplicate([-18, -11, 6, 20, -6, 4, 23, 4, 5, 19, 36]) == True


def test_random_10():
    assert has_duplicate([33, 35, 24, -1, -4, 8, 36]) == False


def test_random_11():
    assert has_duplicate([30, 34, -16, 40, 34, 19, -12, 25]) == True


def test_random_12():
    assert has_duplicate([14, -2, -12, -17, 24, -6, -2, -5, 40]) == True


def test_random_13():
    assert has_duplicate([31, 5, -13, 12, 4, -6, -15, 31, -3, 17]) == True


def test_random_14():
    assert has_duplicate([19, -4, 14, 0, 8, -19, 0]) == True


def test_random_15():
    assert has_duplicate([25, 8, 4, 8, -14, 26, 17, -10, -16]) == True


def test_random_16():
    assert has_duplicate([29, 5, 2, 21, 24, 5, 20, 38, -13, 28, -6]) == True


def test_random_17():
    assert has_duplicate([39, 26, 16, 4, -9, -16, -7]) == False


def test_random_18():
    assert has_duplicate([15, 18, 23, 21, 14, 9, -17, 4]) == False


def test_random_19():
    assert has_duplicate([-6, 28, -20, -6, 13, -2, -5]) == True


def test_random_20():
    assert has_duplicate([30, -2, 14, 15, 1]) == False


def test_random_21():
    assert has_duplicate([33, 19, 24, 34, -4, 28]) == False


def test_random_22():
    assert has_duplicate([31, 36, 16, -7, -12, 26]) == False


def test_random_23():
    assert has_duplicate([9, 37, 12, 4, 38, 1, 11, 27]) == False


def test_random_24():
    assert has_duplicate([-19, -3, -18, 31, 8, -17, 0, 18, -2]) == False


def test_random_25():
    assert has_duplicate([28, 39, 19, -5, -1, 18, 38, 30, 0]) == False


def test_every_call_starts_fresh():
    tests = [test_example, test_all_different, test_several, test_not_the_first, test_apart,
             test_one_number, test_negative_isnt_the_last, test_two_equal, test_two_different,
             test_first_and_last, test_opposite_signs, test_zero_twice, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
