# Tests for valid_anagram.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from valid_anagram import is_anagram


def test_example():
    assert is_anagram("anagram", "nagaram") == True


def test_other_letters():
    assert is_anagram("rat", "car") == False


def test_different_counts():
    assert is_anagram("aacc", "ccac") == False


def test_different_lengths():
    assert is_anagram("ab", "a") == False


def test_same_text():
    assert is_anagram("x", "x") == True


def test_long_text():
    assert is_anagram("ab" * 50_000, "b" * 50_000 + "a" * 50_000) == True


def test_one_letter_more():
    assert is_anagram("a", "ab") == False


def test_other_letters_with_the_same_sum():
    assert is_anagram("ad", "bc") == False


def test_reversed():
    assert is_anagram("abcde", "edcba") == True


def test_one_letter_changed():
    assert is_anagram("aab", "abb") == False


def test_second_is_shorter():
    assert is_anagram("aab", "ab") == False


def test_random_1():
    assert is_anagram('ccbcaac', 'cccbcaa') == True


def test_random_2():
    assert is_anagram('caabca', 'acbcaa') == True


def test_random_3():
    assert is_anagram('cabcbb', 'bcdbba') == False


def test_random_4():
    assert is_anagram('c', 'c') == True


def test_random_5():
    assert is_anagram('abbab', 'babab') == True


def test_random_6():
    assert is_anagram('babc', 'acba') == False


def test_random_7():
    assert is_anagram('aa', 'ac') == False


def test_random_8():
    assert is_anagram('bcaaa', 'cabba') == False


def test_random_9():
    assert is_anagram('cbbbccc', 'bcbcbcc') == True


def test_random_10():
    assert is_anagram('cccaa', 'aacac') == False


def test_random_11():
    assert is_anagram('ccc', 'ccc') == True


def test_random_12():
    assert is_anagram('aac', 'caa') == True


def test_random_13():
    assert is_anagram('bb', 'ab') == False


def test_random_14():
    assert is_anagram('ba', 'ba') == True


def test_random_15():
    assert is_anagram('b', 'a') == False


def test_random_16():
    assert is_anagram('cabba', 'aacbb') == True


def test_random_17():
    assert is_anagram('cacabb', 'ababcc') == True


def test_random_18():
    assert is_anagram('bab', 'acb') == False


def test_random_19():
    assert is_anagram('bacaccb', 'bbaccca') == True


def test_random_20():
    assert is_anagram('cacbbb', 'cbacbb') == True


def test_random_21():
    assert is_anagram('aa', 'aa') == True


def test_random_22():
    assert is_anagram('bb', 'bd') == False


def test_random_23():
    assert is_anagram('babcbb', 'abbabb') == False


def test_random_24():
    assert is_anagram('acac', 'cacb') == False


def test_random_25():
    assert is_anagram('aacbaac', 'aaaaccd') == False


def test_every_call_starts_fresh():
    tests = [test_example, test_other_letters, test_different_counts, test_different_lengths,
             test_same_text, test_one_letter_more, test_other_letters_with_the_same_sum, test_reversed,
             test_one_letter_changed, test_second_is_shorter, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
