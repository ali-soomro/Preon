# Tests for happy_number.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from happy_number import is_happy


def test_example():
    assert is_happy(19) == True


def test_in_circles():
    assert is_happy(2) == False


def test_already_one():
    assert is_happy(1) == True


def test_seven():
    assert is_happy(7) == True


def test_four():
    assert is_happy(4) == False


def test_with_zeros():
    assert is_happy(100) == True


def test_longer():
    assert is_happy(1_111_111) == True


def test_three():
    assert is_happy(3) == False


def test_ten():
    assert is_happy(10) == True


def test_eleven():
    assert is_happy(11) == False


def test_in_the_circle():
    assert is_happy(89) == False


def test_eighty_six():
    assert is_happy(86) == True


def test_a_thousand():
    assert is_happy(1_000) == True


def test_only_nines():
    assert is_happy(999) == False


def test_the_biggest_number():
    assert is_happy(2_147_483_647) == False


def test_random_1():
    assert is_happy(9856) == False


def test_random_2():
    assert is_happy(998872) == False


def test_random_3():
    assert is_happy(72173) == False


def test_random_4():
    assert is_happy(7198) == False


def test_random_5():
    assert is_happy(5200) == False


def test_random_6():
    assert is_happy(49) == True


def test_random_7():
    assert is_happy(18) == False


def test_random_8():
    assert is_happy(4778) == False


def test_random_9():
    assert is_happy(957) == False


def test_random_10():
    assert is_happy(9543) == False


def test_random_11():
    assert is_happy(8558) == False


def test_random_12():
    assert is_happy(104) == False


def test_random_13():
    assert is_happy(71) == False


def test_random_14():
    assert is_happy(608) == True


def test_random_15():
    assert is_happy(212) == False


def test_random_16():
    assert is_happy(26292) == True


def test_random_17():
    assert is_happy(649) == True


def test_random_18():
    assert is_happy(257604) == True


def test_random_19():
    assert is_happy(24529) == True


def test_random_20():
    assert is_happy(13) == True


def test_random_21():
    assert is_happy(82) == True


def test_random_22():
    assert is_happy(181816) == True


def test_random_23():
    assert is_happy(888) == True


def test_random_24():
    assert is_happy(6) == False


def test_random_25():
    assert is_happy(9296) == False


def test_every_call_starts_fresh():
    assert is_happy(2) == False
    assert is_happy(19) == True
    assert is_happy(4) == False
    assert is_happy(1) == True
    assert is_happy(3) == False
    assert is_happy(2) == False
    assert is_happy(19) == True
