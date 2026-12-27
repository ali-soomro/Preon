# Tests for zigzag_conversion.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from zigzag_conversion import zigzag


def test_example():
    assert zigzag("PAYPALISHIRING", 3) == "PAHNAPLSIIGYIR"


def test_four_rows():
    assert zigzag("PAYPALISHIRING", 4) == "PINALSIGYAHRPI"


def test_one_row():
    assert zigzag("ABC", 1) == "ABC"


def test_two_rows():
    assert zigzag("ABCDE", 2) == "ACEBD"


def test_more_rows_than_letters():
    assert zigzag("AB", 5) == "AB"


def test_just_turned_back():
    assert zigzag("ABCDE", 4) == "ABCED"


def test_one_letter():
    assert zigzag("A", 2) == "A"


def test_as_many_rows_as_letters():
    assert zigzag("ABCD", 4) == "ABCD"


def test_two_letters_in_two_rows():
    assert zigzag("AB", 2) == "AB"


def test_three_letters_in_two_rows():
    assert zigzag("ABC", 2) == "ACB"


def test_two_full_turns():
    assert zigzag("ABCDEFGHI", 3) == "AEIBDFHCG"


def test_five_rows():
    assert zigzag("ABCDEFGHIJ", 5) == "AIBHJCGDFE"


def test_symbols_and_small_letters():
    assert zigzag("a,B.c", 3) == "ac,.B"


def test_one_row_of_many():
    assert zigzag("ZIGZAG", 1) == "ZIGZAG"


def test_random_1():
    assert zigzag('XOUVAIKD', 2) == 'XUAKOVID'


def test_random_2():
    assert zigzag('SRFWBYGOPDVQCB', 4) == 'SGCRYOQBFBPVWD'


def test_random_3():
    assert zigzag('LHPYUHSKSAGZT', 4) == 'LSTHHKZPUSGYA'


def test_random_4():
    assert zigzag('FIVNPTDHYPB', 3) == 'FPYINTHPVDB'


def test_random_5():
    assert zigzag('HKPFCHIMEYFD', 6) == 'HFKYDPEFMCIH'


def test_random_6():
    assert zigzag('NACKMG', 2) == 'NCMAKG'


def test_random_7():
    assert zigzag('EFYW', 6) == 'EFYW'


def test_random_8():
    assert zigzag('LFWIHRAPL', 6) == 'LFWLIPHAR'


def test_random_9():
    assert zigzag('KKYQLNJ', 3) == 'KLKQNYJ'


def test_random_10():
    assert zigzag('PHRFMBOAYNYQUA', 3) == 'PMYUHFBANQAROY'


def test_random_11():
    assert zigzag('NVWVGWHRBPRJJP', 6) == 'NRVPJWBJVRPGHW'


def test_random_12():
    assert zigzag('SEUJYXJDXBV', 5) == 'SXEDBUJVJXY'


def test_random_13():
    assert zigzag('CAUOBC', 3) == 'CBAOCU'


def test_random_14():
    assert zigzag('PPJXLINXGDT', 5) == 'PGPXDJNTXIL'


def test_random_15():
    assert zigzag('TZROXIYGA', 6) == 'TZRAOGXYI'


def test_random_16():
    assert zigzag('QJFBKKFXPSIZRNP', 3) == 'QKPRJBKXSZNFFIP'


def test_random_17():
    assert zigzag('CRVVYGGX', 4) == 'CGRGXVYV'


def test_random_18():
    assert zigzag('SOLTK', 5) == 'SOLTK'


def test_random_19():
    assert zigzag('HNELWIGCAC', 5) == 'HANCCEGLIW'


def test_random_20():
    assert zigzag('YZCFHVARREYVCCNE', 2) == 'YCHARYCNZFVREVCE'


def test_random_21():
    assert zigzag('HKKPHW', 4) == 'HKWKHP'


def test_random_22():
    assert zigzag('BXVDFY', 3) == 'BFXDYV'


def test_random_23():
    assert zigzag('SJJLN', 6) == 'SJJLN'


def test_random_24():
    assert zigzag('ZDVCHB', 5) == 'ZDVCBH'


def test_random_25():
    assert zigzag('VOJLUOZFMEQZ', 4) == 'VZOOFZJUMQLE'


def test_every_call_starts_fresh():
    tests = [test_example, test_four_rows, test_one_row, test_two_rows, test_more_rows_than_letters,
             test_just_turned_back, test_one_letter, test_as_many_rows_as_letters,
             test_two_letters_in_two_rows, test_three_letters_in_two_rows, test_two_full_turns,
             test_five_rows, test_symbols_and_small_letters, test_one_row_of_many, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
