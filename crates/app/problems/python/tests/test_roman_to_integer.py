# Tests for roman_to_integer.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from roman_to_integer import from_roman


def test_example():
    assert from_roman("MCMXCIV") == 1994


def test_adding_only():
    assert from_roman("LVIII") == 58


def test_three():
    assert from_roman("III") == 3


def test_four():
    assert from_roman("IV") == 4


def test_forty_nine():
    assert from_roman("XLIX") == 49


def test_one_letter():
    assert from_roman("D") == 500


def test_the_biggest():
    assert from_roman("MMMCMXCIX") == 3999


def test_four_hundred():
    assert from_roman("CDXLIV") == 444


def test_nine():
    assert from_roman("IX") == 9


def test_forty():
    assert from_roman("XL") == 40


def test_ninety_nine():
    assert from_roman("XCIX") == 99


def test_nine_hundred():
    assert from_roman("CM") == 900


def test_every_letter_once():
    assert from_roman("MDCLXVI") == 1666


def test_taken_away_at_the_end():
    assert from_roman("MMXXIV") == 2024


def test_random_1():
    assert from_roman('CMXXXIV') == 934


def test_random_2():
    assert from_roman('MDCCXI') == 1711


def test_random_3():
    assert from_roman('MMDCXXV') == 2625


def test_random_4():
    assert from_roman('MXX') == 1020


def test_random_5():
    assert from_roman('MMDLXXX') == 2580


def test_random_6():
    assert from_roman('DCCLI') == 751


def test_random_7():
    assert from_roman('DCCLXXXVIII') == 788


def test_random_8():
    assert from_roman('MMDCXLI') == 2641


def test_random_9():
    assert from_roman('MCCCXX') == 1320


def test_random_10():
    assert from_roman('DCXXXVIII') == 638


def test_random_11():
    assert from_roman('MMMCCLXVI') == 3266


def test_random_12():
    assert from_roman('MMDCCCXVIII') == 2818


def test_random_13():
    assert from_roman('MMMCLXXX') == 3180


def test_random_14():
    assert from_roman('CMLXII') == 962


def test_random_15():
    assert from_roman('MMCDXXII') == 2422


def test_random_16():
    assert from_roman('MCMXXXVIII') == 1938


def test_random_17():
    assert from_roman('MMMCCXCV') == 3295


def test_random_18():
    assert from_roman('MMDCCCXXXVII') == 2837


def test_random_19():
    assert from_roman('MMMDCCXVI') == 3716


def test_random_20():
    assert from_roman('DLXI') == 561


def test_random_21():
    assert from_roman('XCVIII') == 98


def test_random_22():
    assert from_roman('MMDCCCLXXXV') == 2885


def test_random_23():
    assert from_roman('MMMXLIII') == 3043


def test_random_24():
    assert from_roman('MMMDXXII') == 3522


def test_random_25():
    assert from_roman('DCCXXXIX') == 739


def test_every_call_starts_fresh():
    tests = [test_example, test_adding_only, test_three, test_four, test_forty_nine, test_one_letter,
             test_the_biggest, test_four_hundred, test_nine, test_forty, test_ninety_nine,
             test_nine_hundred, test_every_letter_once, test_taken_away_at_the_end, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
