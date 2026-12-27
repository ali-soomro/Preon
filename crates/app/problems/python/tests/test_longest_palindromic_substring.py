# Tests for longest_palindromic_substring.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from longest_palindromic_substring import longest_palindrome


def test_example():
    assert longest_palindrome("babad") in ("bab", "aba")


def test_even_length():
    assert longest_palindrome("cbbd") == "bb"


def test_one_letter():
    assert longest_palindrome("a") == "a"


def test_all_of_it():
    assert longest_palindrome("racecar") == "racecar"


def test_in_the_middle():
    assert longest_palindrome("xyzabccbaq") == "abccba"


def test_long_text():
    assert longest_palindrome("ab" * 400 + "c" + "ba" * 400) == "ab" * 400 + "c" + "ba" * 400


def test_long_without_one():
    assert len(longest_palindrome("abc" * 700)) == 1


def test_not_just_there_backwards():
    assert longest_palindrome("aacabdkacaa") == "aca"


def test_at_the_start():
    assert longest_palindrome("aab") == "aa"


def test_two_equal_letters():
    assert longest_palindrome("zz") == "zz"


def test_all_equal():
    assert longest_palindrome("aaaaa") == "aaaaa"


def test_at_the_end():
    assert longest_palindrome("xyabba") == "abba"


def test_odd_beats_even():
    assert longest_palindrome("aabcbd") == "bcb"


def test_even_beats_odd():
    assert longest_palindrome("abacddc") == "cddc"


def test_capitals_differ():
    assert longest_palindrome("Abba") == "bb"


def test_random_1():
    assert longest_palindrome('bcdacaaca') == 'acaaca'


def test_random_2():
    assert longest_palindrome('caabbbbb') == 'bbbbb'


def test_random_3():
    assert longest_palindrome('bdbcaadaacbdad') == 'dbcaadaacbd'


def test_random_4():
    assert longest_palindrome('cadaa') == 'ada'


def test_random_5():
    assert longest_palindrome('adbacadacab') == 'bacadacab'


def test_random_6():
    assert longest_palindrome('daacaaccd') == 'aacaa'


def test_random_7():
    assert longest_palindrome('bcaabdbaacd') == 'caabdbaac'


def test_random_8():
    assert longest_palindrome('bdbabbbbbbaabc') == 'abbbbbba'


def test_random_9():
    assert longest_palindrome('acdcbbbbcdb') == 'dcbbbbcd'


def test_random_10():
    assert longest_palindrome('bdba') == 'bdb'


def test_random_11():
    assert longest_palindrome('bbdcb') == 'bb'


def test_random_12():
    assert longest_palindrome('baaabdbaaac') == 'aaabdbaaa'


def test_random_13():
    assert longest_palindrome('adcccaacccb') == 'cccaaccc'


def test_random_14():
    assert longest_palindrome('abcadacd') == 'cadac'


def test_random_15():
    assert longest_palindrome('bdbbbd') == 'dbbbd'


def test_random_16():
    assert longest_palindrome('baabbaa') == 'aabbaa'


def test_random_17():
    assert longest_palindrome('ddbaabb') == 'baab'


def test_random_18():
    assert longest_palindrome('ddabcbbcbaa') == 'abcbbcba'


def test_random_19():
    assert longest_palindrome('baabdcb') == 'baab'


def test_random_20():
    assert longest_palindrome('dbcaaaaaaccc') == 'caaaaaac'


def test_random_21():
    assert longest_palindrome('acdaccccccab') == 'acccccca'


def test_random_22():
    assert longest_palindrome('bbbbbdbd') == 'bbbbb'


def test_random_23():
    assert longest_palindrome('bbbba') == 'bbbb'


def test_random_24():
    assert longest_palindrome('cccaaaacad') == 'caaaac'


def test_random_25():
    assert longest_palindrome('baaaccdccaaadc') == 'aaaccdccaaa'


def test_every_call_starts_fresh():
    tests = [test_even_length, test_one_letter, test_all_of_it, test_in_the_middle,
             test_not_just_there_backwards, test_at_the_start, test_two_equal_letters, test_all_equal,
             test_at_the_end, test_odd_beats_even, test_even_beats_odd, test_capitals_differ,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
