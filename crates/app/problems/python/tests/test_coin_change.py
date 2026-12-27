# Tests for coin_change.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from coin_change import coin_change


def test_example():
    assert coin_change([1, 2, 5], 11) == 3


def test_impossible():
    assert coin_change([2], 3) == -1


def test_nothing_to_pay():
    assert coin_change([1], 0) == 0


def test_biggest_first_is_wrong():
    assert coin_change([1, 3, 4], 6) == 2


def test_not_in_order():
    assert coin_change([5, 2], 9) == 3


def test_large_amount():
    assert coin_change([186, 419, 83, 408], 6_249) == 20


def test_coin_is_too_big():
    assert coin_change([9], 7) == -1


def test_exactly_one_coin():
    assert coin_change([3, 7], 7) == 1


def test_only_small_coins():
    assert coin_change([1], 25) == 25


def test_one_coin_never_fits():
    assert coin_change([5, 100], 15) == 3


def test_odd_amount_from_even_coins():
    assert coin_change([2, 4, 6], 9) == -1


def test_random_1():
    assert coin_change([7, 8, 3, 13], 59) == 5


def test_random_2():
    assert coin_change([6], 54) == 9


def test_random_3():
    assert coin_change([5, 6, 13, 3], 12) == 2


def test_random_4():
    assert coin_change([15, 5, 10, 6], 27) == 3


def test_random_5():
    assert coin_change([8, 3], 7) == -1


def test_random_6():
    assert coin_change([5], 18) == -1


def test_random_7():
    assert coin_change([14], 37) == -1


def test_random_8():
    assert coin_change([5, 14], 49) == 8


def test_random_9():
    assert coin_change([4], 56) == 14


def test_random_10():
    assert coin_change([6, 3, 4, 11], 2) == -1


def test_random_11():
    assert coin_change([4, 7], 50) == 8


def test_random_12():
    assert coin_change([14], 25) == -1


def test_random_13():
    assert coin_change([11], 11) == 1


def test_random_14():
    assert coin_change([7, 9, 4], 38) == 5


def test_random_15():
    assert coin_change([11, 10], 32) == 3


def test_random_16():
    assert coin_change([7, 3], 3) == 1


def test_random_17():
    assert coin_change([2, 15, 6], 28) == 6


def test_random_18():
    assert coin_change([14, 2, 7], 39) == 5


def test_random_19():
    assert coin_change([6, 5, 4], 8) == 2


def test_random_20():
    assert coin_change([5, 12, 3, 4], 45) == 5


def test_random_21():
    assert coin_change([10, 14], 52) == 4


def test_random_22():
    assert coin_change([15, 12, 3, 4], 12) == 1


def test_random_23():
    assert coin_change([5, 9, 8], 48) == 6


def test_random_24():
    assert coin_change([2, 5, 9], 18) == 2


def test_random_25():
    assert coin_change([3, 15, 11], 60) == 4


def test_every_call_starts_fresh():
    tests = [test_example, test_impossible, test_nothing_to_pay, test_biggest_first_is_wrong,
             test_not_in_order, test_large_amount, test_coin_is_too_big, test_exactly_one_coin,
             test_only_small_coins, test_one_coin_never_fits, test_odd_amount_from_even_coins,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
