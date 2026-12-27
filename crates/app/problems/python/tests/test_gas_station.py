# Tests for gas_station.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from gas_station import start_station


def test_example():
    assert start_station([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3


def test_not_enough():
    assert start_station([2, 3, 4], [3, 4, 3]) == -1


def test_one_station():
    assert start_station([5], [4]) == 0


def test_one_station_too_little():
    assert start_station([4], [5]) == -1


def test_the_last():
    assert start_station([1, 1, 4], [2, 2, 1]) == 2


def test_exactly_enough():
    assert start_station([3, 1, 1], [1, 2, 2]) == 0


def test_not_where_you_gain_most():
    assert start_station([3, 4, 1], [1, 1, 6]) == 0


def test_many_stations():
    assert start_station([2] * 30_000 + [0], [1] * 30_000 + [30_001]) == -1


def test_the_first_that_looks_good_isnt():
    assert start_station([2, 1, 5], [1, 3, 3]) == 2


def test_two_stations():
    assert start_station([1, 3], [2, 2]) == 1


def test_not_enough_anywhere():
    assert start_station([1, 1], [2, 2]) == -1


def test_the_last_drive_is_too_long():
    assert start_station([5, 1, 1], [1, 1, 6]) == -1


def test_nothing_at_the_others():
    assert start_station([0, 0, 3], [1, 1, 1]) == 2


def test_in_the_middle():
    assert start_station([1, 5, 1, 1], [2, 1, 2, 2]) == 1


def test_the_first_gain_isnt_enough():
    assert start_station([5, 8, 2, 8], [6, 5, 6, 6]) == 3


def test_random_1():
    assert start_station([6, 1, 5, 0, 0, 4], [5, 3, 5, 8, 7, 6]) == -1


def test_random_2():
    assert start_station([6, 2], [7, 4]) == -1


def test_random_3():
    assert start_station([2, 2, 1, 8], [1, 4, 8, 2]) == -1


def test_random_4():
    assert start_station([6, 0, 6, 5, 9], [8, 1, 7, 7, 1]) == 4


def test_random_5():
    assert start_station([1, 6, 6, 8, 9, 6], [8, 8, 3, 5, 8, 7]) == -1


def test_random_6():
    assert start_station([0, 6], [8, 2]) == -1


def test_random_7():
    assert start_station([6, 8, 3], [7, 4, 5]) == 1


def test_random_8():
    assert start_station([2, 4, 5, 1, 9, 0, 9], [3, 4, 3, 6, 1, 4, 8]) == 4


def test_random_9():
    assert start_station([9, 2, 7, 9], [7, 7, 5, 7]) == 2


def test_random_10():
    assert start_station([8, 6, 8, 5, 2, 1, 3], [1, 6, 3, 4, 7, 4, 8]) == 0


def test_random_11():
    assert start_station([8, 2, 4, 1, 8], [4, 1, 6, 8, 3]) == 4


def test_random_12():
    assert start_station([5, 8, 1, 7], [8, 3, 7, 2]) == 3


def test_random_13():
    assert start_station([1, 9, 7, 3], [5, 1, 6, 5]) == 1


def test_random_14():
    assert start_station([7, 4, 9], [8, 6, 4]) == 2


def test_random_15():
    assert start_station([7, 0, 4, 8], [3, 4, 5, 1]) == 3


def test_random_16():
    assert start_station([9, 0, 1], [2, 1, 5]) == 0


def test_random_17():
    assert start_station([6, 8], [8, 1]) == 1


def test_random_18():
    assert start_station([8, 2, 4, 6, 4, 1], [6, 5, 6, 2, 3, 2]) == 3


def test_random_19():
    assert start_station([9, 0, 3, 3, 7, 5, 9], [5, 1, 5, 3, 8, 7, 4]) == 6


def test_random_20():
    assert start_station([9, 3], [2, 8]) == 0


def test_random_21():
    assert start_station([4, 9, 0], [1, 2, 8]) == 0


def test_random_22():
    assert start_station([4, 5, 7, 4, 3], [5, 6, 1, 5, 6]) == 2


def test_random_23():
    assert start_station([9, 4], [6, 6]) == 0


def test_random_24():
    assert start_station([2, 6, 4, 9], [5, 8, 5, 2]) == 3


def test_random_25():
    assert start_station([4, 0, 9, 5], [2, 6, 5, 2]) == 2


def test_every_call_starts_fresh():
    tests = [test_example, test_not_enough, test_one_station, test_one_station_too_little,
             test_the_last, test_exactly_enough, test_not_where_you_gain_most,
             test_the_first_that_looks_good_isnt, test_two_stations, test_not_enough_anywhere,
             test_the_last_drive_is_too_long, test_nothing_at_the_others, test_in_the_middle,
             test_the_first_gain_isnt_enough, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
