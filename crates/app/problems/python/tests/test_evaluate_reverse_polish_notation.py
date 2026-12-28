# Tests for evaluate_reverse_polish_notation.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from evaluate_reverse_polish_notation import evaluate


def test_example():
    assert evaluate(["2", "1", "+", "3", "*"]) == 9


def test_division():
    assert evaluate(["4", "13", "5", "/", "+"]) == 6


def test_one_number():
    assert evaluate(["-42"]) == -42


def test_order_matters():
    assert evaluate(["5", "3", "-"]) == 2


def test_rounds_towards_zero():
    assert evaluate(["-7", "2", "/"]) == -3


def test_long_one():
    assert evaluate(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22


def test_negative_without_a_rest():
    assert evaluate(["-6", "2", "/"]) == -3


def test_both_negative():
    assert evaluate(["-7", "-2", "/"]) == 3


def test_order_matters_when_dividing():
    assert evaluate(["2", "8", "/"]) == 0


def test_two_operators_at_the_end():
    assert evaluate(["1", "2", "3", "+", "-"]) == -4


def test_times_zero():
    assert evaluate(["7", "0", "*"]) == 0


def test_negative_result():
    assert evaluate(["3", "-5", "*"]) == -15


def test_random_1():
    assert evaluate(['9', '-8', '+', '-11', '8', '*', '*', '-12', '-19', '-14', '+', '*', '/']) == 0


def test_random_2():
    assert evaluate(['4', '14', '/', '-16', '-', '12', '-13', '*', '17', '11', '*', '*', '-']) == 29188


def test_random_3():
    assert evaluate(['16', '-12', '8', '*', '-14', '-1', '/', '+', '-']) == 98


def test_random_4():
    assert evaluate(['-19', '8', '*', '12', '-11', '-', '-', '9', '/']) == -19


def test_random_5():
    assert evaluate(['14', '13', '/', '-16', '*', '-20', '2', '+', '7', '5', '+', '/', '-']) == -15


def test_random_6():
    assert evaluate(['15', '-14', '+', '18', '16', '/', '-', '-5', '7', '+', '-15', '2', '+', '+', '+']) == -11


def test_random_7():
    assert evaluate(['-1', '14', '9', '*', '*']) == -126


def test_random_8():
    assert evaluate(['9', '-4', '+', '6', '-11', '/', '-', '-6', '-7', '-4', '/', '+', '+']) == 0


def test_random_9():
    assert evaluate(['-14', '-9', '-4', '12', '+', '*', '/']) == 0


def test_random_10():
    assert evaluate(['-3', '0', '-16', '-', '/', '11', '-5', '/', '-20', '+', '*']) == 0


def test_random_11():
    assert evaluate(['-19', '18', '-', '-17', '-5', '*', '-', '-9', '/']) == 13


def test_random_12():
    assert evaluate(['20', '12', '*', '-11', '17', '+', '18', '17', '/', '*', '+']) == 246


def test_random_13():
    assert evaluate(['-16', '-9', '-11', '+', '5', '+', '-']) == -1


def test_random_14():
    assert evaluate(['18', '20', '*', '10', '7', '+', '-', '-4', '11', '*', '10', '-', '/']) == -6


def test_random_15():
    assert evaluate(['5', '3', '+', '20', '-', '3', '-15', '6', '-', '-', '*']) == -288


def test_random_16():
    assert evaluate(['20', '12', '+']) == 32


def test_random_17():
    assert evaluate(['-4', '9', '-', '7', '/', '-18', '/']) == 0


def test_random_18():
    assert evaluate(['20', '12', '-', '8', '-7', '+', '*', '9', '-7', '-19', '+', '-', '-']) == -27


def test_random_19():
    assert evaluate(['-2', '-15', '*', '-12', '3', '/', '*', '-5', '13', '-14', '/', '-', '/']) == 24


def test_random_20():
    assert evaluate(['12', '-7', '-7', '-', '-', '11', '-16', '*', '20', '/', '*']) == -96


def test_random_21():
    assert evaluate(['13', '-18', '/', '-15', '13', '+', '-', '-18', '15', '-', '-1', '-12', '/', '*', '-']) == 2


def test_random_22():
    assert evaluate(['7', '-13', '-', '20', '/', '20', '10', '-10', '-', '/', '/']) == 1


def test_random_23():
    assert evaluate(['1', '-11', '+', '-13', '-16', '-', '+', '20', '14', '-', '-1', '10', '+', '/', '-']) == -7


def test_random_24():
    assert evaluate(['16', '0', '*', '7', '-17', '/', '*', '-9', '-14', '+', '-15', '9', '*', '+', '+']) == -158


def test_random_25():
    assert evaluate(['20', '5', '0', '-', '14', '5', '-', '*', '+']) == 65


def test_every_call_starts_fresh():
    tests = [test_example, test_division, test_one_number, test_order_matters, test_rounds_towards_zero,
             test_long_one, test_negative_without_a_rest, test_both_negative,
             test_order_matters_when_dividing, test_two_operators_at_the_end, test_times_zero,
             test_negative_result, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
