# Tests for add_binary.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from add_binary import add_binary


def test_example():
    assert add_binary("11", "1") == "100"


def test_carrying():
    assert add_binary("1010", "1011") == "10101"


def test_zeros():
    assert add_binary("0", "0") == "0"


def test_different_lengths():
    assert add_binary("1", "11111") == "100000"


def test_long_numbers():
    assert add_binary("1" * 300, "1") == "1" + "0" * 300


def test_one_and_one_and_one():
    assert add_binary("11", "11") == "110"


def test_one_is_much_longer():
    assert add_binary("1010", "1") == "1011"
    assert add_binary("1", "1010") == "1011"


def test_zero_and_something():
    assert add_binary("0", "101") == "101"


def test_one_and_one():
    assert add_binary("1", "1") == "10"


def test_nothing_to_carry():
    assert add_binary("1010", "101") == "1111"


def test_carrying_stops_halfway():
    assert add_binary("10011", "1") == "10100"


def test_both_long():
    assert add_binary("1" * 200, "1" * 200) == "1" * 200 + "0"


def test_random_1():
    assert add_binary('111001', '0') == '111001'


def test_random_2():
    assert add_binary('110000010', '0') == '110000010'


def test_random_3():
    assert add_binary('11000111', '0') == '11000111'


def test_random_4():
    assert add_binary('10011110', '11') == '10100001'


def test_random_5():
    assert add_binary('1100101', '1010101110') == '1100010011'


def test_random_6():
    assert add_binary('10', '0') == '10'


def test_random_7():
    assert add_binary('100100000', '110110110') == '1011010110'


def test_random_8():
    assert add_binary('110110011', '100') == '110110111'


def test_random_9():
    assert add_binary('111010001', '100011') == '111110100'


def test_random_10():
    assert add_binary('1011000100', '10010100010') == '11101100110'


def test_random_11():
    assert add_binary('100110010', '0') == '100110010'


def test_random_12():
    assert add_binary('101', '11100000') == '11100101'


def test_random_13():
    assert add_binary('11000', '10001001111') == '10001100111'


def test_random_14():
    assert add_binary('1001100010', '101') == '1001100111'


def test_random_15():
    assert add_binary('101011110', '1000') == '101100110'


def test_random_16():
    assert add_binary('11', '111111010000') == '111111010011'


def test_random_17():
    assert add_binary('101000', '11111011100') == '100000000100'


def test_random_18():
    assert add_binary('1010', '111') == '10001'


def test_random_19():
    assert add_binary('1', '0') == '1'


def test_random_20():
    assert add_binary('110101110101', '11') == '110101111000'


def test_random_21():
    assert add_binary('111100110', '0') == '111100110'


def test_random_22():
    assert add_binary('110000011', '11') == '110000110'


def test_random_23():
    assert add_binary('10', '10') == '100'


def test_random_24():
    assert add_binary('1001011', '1110') == '1011001'


def test_random_25():
    assert add_binary('1111001011', '110111111011') == '1000111000110'


def test_every_call_starts_fresh():
    tests = [test_example, test_carrying, test_zeros, test_different_lengths, test_one_and_one_and_one,
             test_one_is_much_longer, test_zero_and_something, test_one_and_one, test_nothing_to_carry,
             test_carrying_stops_halfway, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
