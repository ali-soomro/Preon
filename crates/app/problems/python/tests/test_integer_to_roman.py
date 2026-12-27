# Tests for integer_to_roman.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from integer_to_roman import to_roman


def test_example():
    assert to_roman(3749) == "MMMDCCXLIX"


def test_adding_only():
    assert to_roman(58) == "LVIII"


def test_nines():
    assert to_roman(1994) == "MCMXCIV"


def test_four():
    assert to_roman(4) == "IV"


def test_one():
    assert to_roman(1) == "I"


def test_four_hundred():
    assert to_roman(400) == "CD"


def test_round_number():
    assert to_roman(1000) == "M"


def test_the_biggest():
    assert to_roman(3999) == "MMMCMXCIX"


def test_three():
    assert to_roman(3) == "III"


def test_five():
    assert to_roman(5) == "V"


def test_nine():
    assert to_roman(9) == "IX"


def test_only_fours():
    assert to_roman(444) == "CDXLIV"


def test_only_nines():
    assert to_roman(999) == "CMXCIX"


def test_only_eights():
    assert to_roman(888) == "DCCCLXXXVIII"


def test_zeros_in_between():
    assert to_roman(2001) == "MMI"


def test_every_letter_once():
    assert to_roman(1666) == "MDCLXVI"


def test_random_1():
    assert to_roman(1810) == 'MDCCCX'


def test_random_2():
    assert to_roman(3322) == 'MMMCCCXXII'


def test_random_3():
    assert to_roman(3479) == 'MMMCDLXXIX'


def test_random_4():
    assert to_roman(3217) == 'MMMCCXVII'


def test_random_5():
    assert to_roman(1840) == 'MDCCCXL'


def test_random_6():
    assert to_roman(1806) == 'MDCCCVI'


def test_random_7():
    assert to_roman(735) == 'DCCXXXV'


def test_random_8():
    assert to_roman(1131) == 'MCXXXI'


def test_random_9():
    assert to_roman(1315) == 'MCCCXV'


def test_random_10():
    assert to_roman(3011) == 'MMMXI'


def test_random_11():
    assert to_roman(292) == 'CCXCII'


def test_random_12():
    assert to_roman(3362) == 'MMMCCCLXII'


def test_random_13():
    assert to_roman(3645) == 'MMMDCXLV'


def test_random_14():
    assert to_roman(754) == 'DCCLIV'


def test_random_15():
    assert to_roman(2422) == 'MMCDXXII'


def test_random_16():
    assert to_roman(1202) == 'MCCII'


def test_random_17():
    assert to_roman(2060) == 'MMLX'


def test_random_18():
    assert to_roman(2389) == 'MMCCCLXXXIX'


def test_random_19():
    assert to_roman(2057) == 'MMLVII'


def test_random_20():
    assert to_roman(1651) == 'MDCLI'


def test_random_21():
    assert to_roman(740) == 'DCCXL'


def test_random_22():
    assert to_roman(1409) == 'MCDIX'


def test_random_23():
    assert to_roman(573) == 'DLXXIII'


def test_random_24():
    assert to_roman(1425) == 'MCDXXV'


def test_random_25():
    assert to_roman(493) == 'CDXCIII'


def test_every_call_starts_fresh():
    tests = [test_example, test_adding_only, test_nines, test_four, test_one, test_four_hundred,
             test_round_number, test_the_biggest, test_three, test_five, test_nine, test_only_fours,
             test_only_nines, test_only_eights, test_zeros_in_between, test_every_letter_once,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
