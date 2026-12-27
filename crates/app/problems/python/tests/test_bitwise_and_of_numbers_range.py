# Tests for bitwise_and_of_numbers_range.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from bitwise_and_of_numbers_range import and_range


def test_example():
    assert and_range(5, 7) == 4


def test_zero():
    assert and_range(0, 0) == 0


def test_one_number():
    assert and_range(6, 6) == 6


def test_nothing_in_common():
    assert and_range(1, 2_147_483_647) == 0


def test_two_numbers():
    assert and_range(12, 13) == 12


def test_longer_start():
    assert and_range(26, 30) == 24


def test_billions():
    assert and_range(2 ** 30, 2 ** 31 - 1) == 2 ** 30


def test_just_over_a_power_of_two():
    assert and_range(3, 4) == 0


def test_from_zero():
    assert and_range(0, 9) == 0


def test_biggest_number():
    assert and_range(2_147_483_647, 2_147_483_647) == 2_147_483_647


def test_two_biggest_numbers():
    assert and_range(2_147_483_646, 2_147_483_647) == 2_147_483_646


def test_ends_look_alike():
    assert and_range(9, 13) == 8


def test_only_the_ends_share_a_one():
    assert and_range(5, 9) == 0


def test_random_1():
    assert and_range(160, 161) == 160


def test_random_2():
    assert and_range(8, 12) == 8


def test_random_3():
    assert and_range(188, 189) == 188


def test_random_4():
    assert and_range(850949996, 850949996) == 850949996


def test_random_5():
    assert and_range(44391, 44393) == 44384


def test_random_6():
    assert and_range(51, 51) == 51


def test_random_7():
    assert and_range(2, 6) == 0


def test_random_8():
    assert and_range(629623417, 629623420) == 629623416


def test_random_9():
    assert and_range(23, 24) == 16


def test_random_10():
    assert and_range(2, 4) == 0


def test_random_11():
    assert and_range(23, 26) == 16


def test_random_12():
    assert and_range(20, 21) == 20


def test_random_13():
    assert and_range(1, 3) == 0


def test_random_14():
    assert and_range(13086, 13086) == 13086


def test_random_15():
    assert and_range(2, 5) == 0


def test_random_16():
    assert and_range(86841562, 86841565) == 86841560


def test_random_17():
    assert and_range(12, 18) == 0


def test_random_18():
    assert and_range(4, 7) == 4


def test_random_19():
    assert and_range(504122781, 504122799) == 504122752


def test_random_20():
    assert and_range(21717, 21718) == 21716


def test_random_21():
    assert and_range(13, 13) == 13


def test_random_22():
    assert and_range(57976, 57978) == 57976


def test_random_23():
    assert and_range(202, 203) == 202


def test_random_24():
    assert and_range(134, 134) == 134


def test_random_25():
    assert and_range(58, 59) == 58


def test_every_call_starts_fresh():
    tests = [test_example, test_zero, test_one_number, test_nothing_in_common, test_two_numbers,
             test_longer_start, test_just_over_a_power_of_two, test_from_zero, test_biggest_number,
             test_two_biggest_numbers, test_ends_look_alike, test_only_the_ends_share_a_one,
             test_random_2, test_random_6, test_random_7, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_15, test_random_17, test_random_18,
             test_random_21, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
