# Tests for contains_duplicate_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from contains_duplicate_ii import nearby_duplicate


def test_example():
    assert nearby_duplicate([1, 2, 3, 1], 3) == True


def test_next_to_each_other():
    assert nearby_duplicate([1, 0, 1, 1], 1) == True


def test_too_far():
    assert nearby_duplicate([1, 2, 3, 1, 2, 3], 2) == False


def test_first_far_and_then_near():
    assert nearby_duplicate([4, 1, 2, 3, 4, 4], 1) == True


def test_one_too_far():
    assert nearby_duplicate([5, 6, 5], 1) == False


def test_zero_apart():
    assert nearby_duplicate([1, 1], 0) == False


def test_one_number():
    assert nearby_duplicate([1], 5) == False


def test_long_list():
    assert nearby_duplicate(list(range(60_000)), 60_000) == False


def test_exactly_k_apart():
    assert nearby_duplicate([5, 6, 5], 2) == True


def test_k_is_longer_than_the_list():
    assert nearby_duplicate([1, 2, 1], 100) == True


def test_all_different():
    assert nearby_duplicate([1, 2, 3, 4], 3) == False


def test_the_last_two():
    assert nearby_duplicate([1, 2, 3, 4, 4], 1) == True


def test_always_too_far():
    assert nearby_duplicate([1, 2, 3, 1, 2, 3, 1], 2) == False


def test_negative_numbers():
    assert nearby_duplicate([-1, 1, -1], 2) == True


def test_only_the_sign_differs():
    assert nearby_duplicate([-1, 1], 1) == False


def test_random_1():
    assert nearby_duplicate([3, 2, 1], 2) == False


def test_random_2():
    assert nearby_duplicate([2, 7, 7], 5) == True


def test_random_3():
    assert nearby_duplicate([5, 7, 5], 2) == True


def test_random_4():
    assert nearby_duplicate([2, 5, 3, 5, 3, 2, 6, 3], 5) == True


def test_random_5():
    assert nearby_duplicate([6, 2, 2, 2, 6, 2, 0, 4], 5) == True


def test_random_6():
    assert nearby_duplicate([2, 6, 2, 4], 2) == True


def test_random_7():
    assert nearby_duplicate([3, 6, 4], 2) == False


def test_random_8():
    assert nearby_duplicate([0, 3, 2, 5, 4, 6, 7], 2) == False


def test_random_9():
    assert nearby_duplicate([0, 4, 1, 1, 0, 2], 4) == True


def test_random_10():
    assert nearby_duplicate([1, 3, 2], 2) == False


def test_random_11():
    assert nearby_duplicate([4, 4, 2, 7, 3], 4) == True


def test_random_12():
    assert nearby_duplicate([6, 7, 1, 6], 5) == True


def test_random_13():
    assert nearby_duplicate([6, 6, 2, 7], 3) == True


def test_random_14():
    assert nearby_duplicate([1, 5, 2], 2) == False


def test_random_15():
    assert nearby_duplicate([5, 0, 3, 0, 7], 2) == True


def test_random_16():
    assert nearby_duplicate([5, 3, 2, 7, 5, 7, 0, 3], 1) == False


def test_random_17():
    assert nearby_duplicate([3, 1, 5, 6, 2, 6, 1], 1) == False


def test_random_18():
    assert nearby_duplicate([7, 3, 7], 3) == True


def test_random_19():
    assert nearby_duplicate([1, 2, 7, 1, 4, 4, 7, 2], 4) == True


def test_random_20():
    assert nearby_duplicate([6, 0, 4, 3], 2) == False


def test_random_21():
    assert nearby_duplicate([2, 3, 2, 2, 0, 7, 5, 5, 1], 4) == True


def test_random_22():
    assert nearby_duplicate([4, 0, 7, 3], 2) == False


def test_random_23():
    assert nearby_duplicate([6, 2, 6, 7, 5], 1) == False


def test_random_24():
    assert nearby_duplicate([0, 2, 1], 5) == False


def test_random_25():
    assert nearby_duplicate([6, 3, 7, 5, 4, 2], 5) == False


def test_every_call_starts_fresh():
    tests = [test_example, test_next_to_each_other, test_too_far, test_first_far_and_then_near,
             test_one_too_far, test_zero_apart, test_one_number, test_exactly_k_apart,
             test_k_is_longer_than_the_list, test_all_different, test_the_last_two, test_always_too_far,
             test_negative_numbers, test_only_the_sign_differs, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
