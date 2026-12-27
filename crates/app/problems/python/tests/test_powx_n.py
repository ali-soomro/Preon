# Tests for powx_n.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from powx_n import power


def test_example():
    assert power(2, 10) == 1024


def test_negative_power():
    assert power(2, -2) == 0.25


def test_fraction():
    assert round(power(2.1, 3), 5) == 9.261


def test_to_the_power_of_zero():
    assert power(5, 0) == 1


def test_negative_number():
    assert power(-2, 3) == -8


def test_both_negative():
    assert power(-2, -3) == -0.125


def test_odd_power():
    assert power(3, 7) == 2187


def test_billions():
    assert power(1, 2_000_000_001) == 1
    assert power(-1, 2_000_000_001) == -1


def test_zero():
    assert power(0, 5) == 0


def test_to_the_power_of_one():
    assert power(-7, 1) == -7


def test_to_the_power_of_minus_one():
    assert power(4, -1) == 0.25


def test_negative_number_even_power():
    assert power(-3, 4) == 81


def test_half():
    assert power(0.5, 3) == 0.125


def test_minus_one_to_nothing():
    assert power(-1, 0) == 1


def test_smallest_possible_power():
    assert power(1, -2_147_483_648) == 1
    assert power(-1, -2_147_483_648) == 1


def test_random_1():
    assert power(7, 1) == 7


def test_random_2():
    assert power(10, 5) == 100000


def test_random_3():
    assert power(-3, 6) == 729


def test_random_4():
    assert power(4, -8) == 1.52587890625e-05


def test_random_5():
    assert power(4, -7) == 6.103515625e-05


def test_random_6():
    assert power(3, 8) == 6561


def test_random_7():
    assert power(-0.5, -5) == -32.0


def test_random_8():
    assert power(0.5, -6) == 64.0


def test_random_9():
    assert power(1.5, 4) == 5.0625


def test_random_10():
    assert power(1.5, 6) == 11.390625


def test_random_11():
    assert power(0.5, 4) == 0.0625


def test_random_12():
    assert power(7, 9) == 40353607


def test_random_13():
    assert power(-0.5, -1) == -2.0


def test_random_14():
    assert power(7, 4) == 2401


def test_random_15():
    assert power(1, -8) == 1.0


def test_random_16():
    assert power(3, 1) == 3


def test_random_17():
    assert power(3, 6) == 729


def test_random_18():
    assert power(5, 7) == 78125


def test_random_19():
    assert power(5, 2) == 25


def test_random_20():
    assert power(2, -3) == 0.125


def test_random_21():
    assert power(2, 1) == 2


def test_random_22():
    assert power(0.5, -3) == 8.0


def test_random_23():
    assert power(-2, -6) == 0.015625


def test_random_24():
    assert power(2, 2) == 4


def test_random_25():
    assert power(-3, 3) == -27


def test_every_call_starts_fresh():
    tests = [test_example, test_negative_power, test_to_the_power_of_zero, test_negative_number,
             test_both_negative, test_odd_power, test_zero, test_to_the_power_of_one,
             test_to_the_power_of_minus_one, test_negative_number_even_power, test_half,
             test_minus_one_to_nothing, test_smallest_possible_power, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
