# Tests for ransom_note.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from ransom_note import can_write


def test_example():
    assert can_write("aa", "aab") == True


def test_not_enough():
    assert can_write("aa", "ab") == False


def test_missing_letter():
    assert can_write("a", "b") == False


def test_exactly_enough():
    assert can_write("abc", "cba") == True


def test_longer_note():
    assert can_write("aaa", "a") == False


def test_second_letter_is_missing():
    assert can_write("ab", "a") == False


def test_others_in_between():
    assert can_write("ac", "abc") == True


def test_one_letter():
    assert can_write("a", "a") == True


def test_magazine_is_shorter():
    assert can_write("abcd", "abc") == False


def test_last_letter_runs_out():
    assert can_write("abca", "abcb") == False


def test_order_doesnt_matter():
    assert can_write("cab", "xbyazc") == True


def test_random_1():
    assert can_write('aaa', 'acda') == False


def test_random_2():
    assert can_write('abb', 'dbbcbdaca') == True


def test_random_3():
    assert can_write('cca', 'babdadc') == False


def test_random_4():
    assert can_write('caba', 'bacbcdcb') == False


def test_random_5():
    assert can_write('ccc', 'bbd') == False


def test_random_6():
    assert can_write('bc', 'cbcddadc') == True


def test_random_7():
    assert can_write('cbccb', 'bbbacabc') == False


def test_random_8():
    assert can_write('bbaa', 'bcdc') == False


def test_random_9():
    assert can_write('ccaac', 'cacbacaac') == True


def test_random_10():
    assert can_write('ccc', 'aca') == False


def test_random_11():
    assert can_write('babb', 'adabdc') == False


def test_random_12():
    assert can_write('baab', 'cbacd') == False


def test_random_13():
    assert can_write('b', 'bbcbb') == True


def test_random_14():
    assert can_write('cbc', 'baaaabbc') == False


def test_random_15():
    assert can_write('c', 'addacdda') == True


def test_random_16():
    assert can_write('babcc', 'dadd') == False


def test_random_17():
    assert can_write('bcaaa', 'cddbdac') == False


def test_random_18():
    assert can_write('ccccc', 'dbaad') == False


def test_random_19():
    assert can_write('bc', 'dbabcccd') == True


def test_random_20():
    assert can_write('aac', 'bacbadac') == True


def test_random_21():
    assert can_write('ac', 'aaadbcdbb') == True


def test_random_22():
    assert can_write('ca', 'abcbc') == True


def test_random_23():
    assert can_write('acbc', 'ccdcdab') == True


def test_random_24():
    assert can_write('bcac', 'abbbaacca') == True


def test_random_25():
    assert can_write('b', 'aaaba') == True


def test_every_call_starts_fresh():
    tests = [test_example, test_not_enough, test_missing_letter, test_exactly_enough, test_longer_note,
             test_second_letter_is_missing, test_others_in_between, test_one_letter,
             test_magazine_is_shorter, test_last_letter_runs_out, test_order_doesnt_matter,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
