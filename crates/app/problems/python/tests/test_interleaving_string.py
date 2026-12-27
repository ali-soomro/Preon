# Tests for interleaving_string.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from interleaving_string import is_woven


def test_example():
    assert is_woven("aabcc", "dbbca", "aadbbcbcac") == True


def test_not_possible():
    assert is_woven("aabcc", "dbbca", "aadbbbaccc") == False


def test_all_empty():
    assert is_woven("", "", "") == True


def test_letters_missing():
    assert is_woven("a", "b", "a") == False


def test_one_is_empty():
    assert is_woven("", "abc", "abc") == True


def test_wrong_order():
    assert is_woven("ab", "cd", "bacd") == False


def test_the_first_that_fits_isnt_best():
    assert is_woven("aab", "aac", "aacaab") == True


def test_long_texts():
    assert is_woven("a" * 25 + "b", "a" * 25 + "c", "a" * 50 + "bd") == False


def test_no_letter_counts_twice():
    assert is_woven("ab", "ab", "abba") == False


def test_text_is_too_long():
    assert is_woven("a", "b", "abc") == False


def test_one_after_the_other():
    assert is_woven("ab", "cd", "cdab") == True


def test_taking_turns():
    assert is_woven("ace", "bdf", "abcdef") == True


def test_second_is_empty():
    assert is_woven("abc", "", "acb") == False


def test_other_letters():
    assert is_woven("ab", "cd", "abce") == False


def test_nothing_from_something():
    assert is_woven("a", "", "") == False


def test_random_1():
    assert is_woven('ba', 'cccb', 'ccbacb') == True


def test_random_2():
    assert is_woven('ababa', 'bbaba', 'bababababa') == True


def test_random_3():
    assert is_woven('abab', 'bbba', 'ababbbba') == True


def test_random_4():
    assert is_woven('cabbc', 'bbca', 'bcabbbcca') == True


def test_random_5():
    assert is_woven('bbbaa', 'baaab', 'bbbaabaaab') == True


def test_random_6():
    assert is_woven('cab', 'bbbab', 'cbbababb') == True


def test_random_7():
    assert is_woven('bb', 'abaa', 'aabbab') == False


def test_random_8():
    assert is_woven('aa', 'bbab', 'bbabaa') == True


def test_random_9():
    assert is_woven('a', 'b', 'ab') == True


def test_random_10():
    assert is_woven('cc', 'aca', 'accac') == True


def test_random_11():
    assert is_woven('aaa', 'aca', 'aaaaca') == True


def test_random_12():
    assert is_woven('baca', 'ccc', 'baccacc') == True


def test_random_13():
    assert is_woven('bbb', 'a', 'abbb') == True


def test_random_14():
    assert is_woven('accba', 'bcbc', 'cbbcaccba') == False


def test_random_15():
    assert is_woven('a', 'b', 'ba') == True


def test_random_16():
    assert is_woven('abab', 'bb', 'abbbba') == False


def test_random_17():
    assert is_woven('aac', 'b', 'baca') == False


def test_random_18():
    assert is_woven('cbbba', 'aa', 'abcbaba') == False


def test_random_19():
    assert is_woven('acbcb', 'abbb', 'bcabbcbab') == False


def test_random_20():
    assert is_woven('abbbb', 'b', 'bbbabb') == False


def test_random_21():
    assert is_woven('bac', 'abb', 'babcab') == False


def test_random_22():
    assert is_woven('aca', 'cabb', 'aaccabb') == False


def test_random_23():
    assert is_woven('bbabb', 'aaab', 'bbaabbbaa') == False


def test_random_24():
    assert is_woven('aa', 'bbab', 'abbbaa') == False


def test_random_25():
    assert is_woven('b', 'cabab', 'cbbbaa') == False


def test_every_call_starts_fresh():
    tests = [test_example, test_not_possible, test_all_empty, test_letters_missing, test_one_is_empty,
             test_wrong_order, test_the_first_that_fits_isnt_best, test_long_texts,
             test_no_letter_counts_twice, test_text_is_too_long, test_one_after_the_other,
             test_taking_turns, test_second_is_empty, test_other_letters, test_nothing_from_something,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
