# Tests for number_of_1_bits.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from number_of_1_bits import count_ones


def test_example():
    assert count_ones(11) == 3


def test_only_one():
    assert count_ones(128) == 1


def test_many():
    assert count_ones(2147483645) == 30


def test_zero():
    assert count_ones(0) == 0


def test_all_ones():
    assert count_ones(2 ** 40 - 1) == 40


def test_two():
    assert count_ones(2) == 1


def test_one():
    assert count_ones(1) == 1


def test_three():
    assert count_ones(3) == 2


def test_every_other_one():
    assert count_ones(1_431_655_765) == 16


def test_just_after_a_power_of_two():
    assert count_ones(1_025) == 2


def test_far_up():
    assert count_ones(2 ** 50) == 1


def test_random_1():
    assert count_ones(1217939274) == 12


def test_random_2():
    assert count_ones(38459) == 9


def test_random_3():
    assert count_ones(299820604453) == 20


def test_random_4():
    assert count_ones(14780) == 9


def test_random_5():
    assert count_ones(559886766625019432) == 26


def test_random_6():
    assert count_ones(5) == 2


def test_random_7():
    assert count_ones(1892133372) == 18


def test_random_8():
    assert count_ones(133) == 3


def test_random_9():
    assert count_ones(9) == 2


def test_random_10():
    assert count_ones(27568) == 8


def test_random_11():
    assert count_ones(468186237791) == 18


def test_random_12():
    assert count_ones(983814309422) == 21


def test_random_13():
    assert count_ones(148) == 3


def test_random_14():
    assert count_ones(118496796068287579) == 28


def test_random_15():
    assert count_ones(943352111596448334) == 34


def test_random_16():
    assert count_ones(1054953516629) == 18


def test_random_17():
    assert count_ones(452263419751) == 18


def test_random_18():
    assert count_ones(191191334624) == 18


def test_random_19():
    assert count_ones(622482433003) == 21


def test_random_20():
    assert count_ones(7) == 3


def test_random_21():
    assert count_ones(177) == 4


def test_random_22():
    assert count_ones(8) == 1


def test_random_23():
    assert count_ones(6357002395217945) == 26


def test_random_24():
    assert count_ones(237) == 6


def test_random_25():
    assert count_ones(52622) == 9


def test_every_call_starts_fresh():
    assert count_ones(0) == 0
    assert count_ones(2 ** 40 - 1) == 40
    assert count_ones(128) == 1
    assert count_ones(943352111596448334) == 34
    assert count_ones(3) == 2
    assert count_ones(0) == 0
    assert count_ones(2 ** 40 - 1) == 40
