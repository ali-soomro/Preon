# Tests for sqrtx.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from sqrtx import whole_root


def test_example():
    assert whole_root(8) == 2


def test_exact():
    assert whole_root(4) == 2


def test_zero():
    assert whole_root(0) == 0


def test_one():
    assert whole_root(1) == 1


def test_just_below():
    assert whole_root(2147395599) == 46339


def test_just_there():
    assert whole_root(2147395600) == 46340


def test_very_big():
    assert whole_root(10 ** 18 - 1) == 999_999_999


def test_two():
    assert whole_root(2) == 1


def test_three():
    assert whole_root(3) == 1


def test_nine():
    assert whole_root(9) == 3


def test_just_below_sixteen():
    assert whole_root(15) == 3


def test_just_above_nine():
    assert whole_root(10) == 3


def test_root_is_just_too_big_for_an_int():
    assert whole_root(4_611_686_018_427_387_904) == 2_147_483_648


def test_just_below_that():
    assert whole_root(4_611_686_018_427_387_903) == 2_147_483_647


def test_biggest_int():
    assert whole_root(2_147_483_647) == 46_340


def test_random_1():
    assert whole_root(25) == 5


def test_random_2():
    assert whole_root(50) == 7


def test_random_3():
    assert whole_root(9316689529) == 96523


def test_random_4():
    assert whole_root(212916891755583) == 14591671


def test_random_5():
    assert whole_root(288) == 16


def test_random_6():
    assert whole_root(410423) == 640


def test_random_7():
    assert whole_root(712597238570943505) == 844154748


def test_random_8():
    assert whole_root(737774244) == 27162


def test_random_9():
    assert whole_root(83) == 9


def test_random_10():
    assert whole_root(65) == 8


def test_random_11():
    assert whole_root(913674386380364568) == 955863162


def test_random_12():
    assert whole_root(6617009024) == 81344


def test_random_13():
    assert whole_root(198866405) == 14102


def test_random_14():
    assert whole_root(1848) == 42


def test_random_15():
    assert whole_root(576) == 24


def test_random_16():
    assert whole_root(483) == 21


def test_random_17():
    assert whole_root(228052083) == 15101


def test_random_18():
    assert whole_root(1465358400) == 38280


def test_random_19():
    assert whole_root(7397) == 86


def test_random_20():
    assert whole_root(864900) == 930


def test_random_21():
    assert whole_root(305606083777883001) == 552816501


def test_random_22():
    assert whole_root(6586458649) == 81157


def test_random_23():
    assert whole_root(19888096035075921) == 141025161


def test_random_24():
    assert whole_root(786959670426660676) == 887107474


def test_random_25():
    assert whole_root(1614352041) == 40179


def test_every_call_starts_fresh():
    tests = [test_example, test_exact, test_zero, test_one, test_just_below, test_just_there, test_two,
             test_three, test_nine, test_just_below_sixteen, test_just_above_nine,
             test_root_is_just_too_big_for_an_int, test_just_below_that, test_biggest_int,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
