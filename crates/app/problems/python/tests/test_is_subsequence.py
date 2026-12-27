# Tests for is_subsequence.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from is_subsequence import is_subsequence


def test_example():
    assert is_subsequence("abc", "ahbgdc") == True


def test_one_letter_missing():
    assert is_subsequence("axc", "ahbgdc") == False


def test_nothing_to_find():
    assert is_subsequence("", "abc") == True


def test_wrong_order():
    assert is_subsequence("ba", "ab") == False


def test_needs_two():
    assert is_subsequence("aa", "ab") == False


def test_all_of_it():
    assert is_subsequence("abc", "abc") == True


def test_empty_text():
    assert is_subsequence("a", "") == False


def test_needs_a_later_copy():
    assert is_subsequence("ba", "aba") == True


def test_both_empty():
    assert is_subsequence("", "") == True


def test_longer_than_the_text():
    assert is_subsequence("abcd", "abc") == False


def test_only_the_last_letter():
    assert is_subsequence("c", "abc") == True


def test_exactly_enough_copies():
    assert is_subsequence("aaa", "abaca") == True


def test_one_copy_too_few():
    assert is_subsequence("aaaa", "abaca") == False


def test_only_the_last_one_is_missing():
    assert is_subsequence("abx", "aabb") == False


def test_capitals_differ():
    assert is_subsequence("A", "abc") == False


def test_random_1():
    assert is_subsequence('aab', 'aab') == True


def test_random_2():
    assert is_subsequence('bdcb', 'bdcb') == True


def test_random_3():
    assert is_subsequence('d', 'dcacdcb') == True


def test_random_4():
    assert is_subsequence('ddd', 'dbdaadbad') == True


def test_random_5():
    assert is_subsequence('d', 'caccbcbdd') == True


def test_random_6():
    assert is_subsequence('aa', 'cdbabacb') == True


def test_random_7():
    assert is_subsequence('b', 'dab') == True


def test_random_8():
    assert is_subsequence('bab', 'bcbadbcac') == True


def test_random_9():
    assert is_subsequence('ad', 'cbdabda') == True


def test_random_10():
    assert is_subsequence('ba', 'bdbbcabba') == True


def test_random_11():
    assert is_subsequence('ccadca', 'cbcadcabd') == True


def test_random_12():
    assert is_subsequence('bab', 'ccabdbdcba') == False


def test_random_13():
    assert is_subsequence('dd', 'ddadbcb') == True


def test_random_14():
    assert is_subsequence('aa', 'aaa') == True


def test_random_15():
    assert is_subsequence('ad', 'cccc') == False


def test_random_16():
    assert is_subsequence('cccc', 'badbdda') == False


def test_random_17():
    assert is_subsequence('bddb', 'abcddcdcd') == False


def test_random_18():
    assert is_subsequence('bb', 'daadabad') == False


def test_random_19():
    assert is_subsequence('ca', 'bbabdcbdb') == False


def test_random_20():
    assert is_subsequence('d', 'bca') == False


def test_random_21():
    assert is_subsequence('adbd', 'baadbcac') == False


def test_random_22():
    assert is_subsequence('aab', 'dab') == False


def test_random_23():
    assert is_subsequence('aad', 'dbc') == False


def test_random_24():
    assert is_subsequence('cbbd', 'dccddab') == False


def test_random_25():
    assert is_subsequence('da', 'cbbab') == False


def test_every_call_starts_fresh():
    tests = [test_example, test_one_letter_missing, test_nothing_to_find, test_wrong_order,
             test_needs_two, test_all_of_it, test_empty_text, test_needs_a_later_copy, test_both_empty,
             test_longer_than_the_text, test_only_the_last_letter, test_exactly_enough_copies,
             test_one_copy_too_few, test_only_the_last_one_is_missing, test_capitals_differ,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
