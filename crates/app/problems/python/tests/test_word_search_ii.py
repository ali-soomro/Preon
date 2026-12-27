# Tests for word_search_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from word_search_ii import find_words


def test_example():
    assert sorted(find_words(["oaan", "etae", "ihkr", "iflv"], ["oath", "pea", "eat", "rain"])) == ["eat", "oath"]


def test_same_cell_twice():
    assert sorted(find_words(["ab", "cd"], ["aba", "abdb"])) == []


def test_one_cell():
    assert sorted(find_words(["a"], ["a", "aa"])) == ["a"]


def test_one_inside_another():
    assert sorted(find_words(["abc"], ["abc", "a", "ab", "ac"])) == ["a", "ab", "abc"]


def test_backwards():
    assert sorted(find_words(["abc"], ["cba"])) == ["cba"]


def test_not_diagonally():
    assert sorted(find_words(["ab", "cd"], ["ad", "bd"])) == ["bd"]


def test_found_in_two_places():
    assert sorted(find_words(["aba"], ["ab"])) == ["ab"]


def test_back_after_a_dead_end():
    assert sorted(find_words(["cac", "bcc"], ["acccb"])) == ["acccb"]


def test_one_column():
    assert sorted(find_words(["a", "b", "c"], ["abc", "cb", "ac"])) == ["abc", "cb"]


def test_all_the_way_round():
    assert sorted(find_words(["ab", "dc"], ["abcd", "dcba", "abcda"])) == ["abcd", "dcba"]


def test_two_words_share_a_cell():
    assert sorted(find_words(["cat", "xox"], ["cat", "tac", "ao"])) == ["ao", "cat", "tac"]


def test_same_start_other_ends():
    assert sorted(find_words(["car", "xtx"], ["car", "cat", "can"])) == ["car", "cat"]


def test_not_enough_of_a_letter():
    assert sorted(find_words(["aa", "aa"], ["aaaa", "aaaaa"])) == ["aaaa"]


def test_not_over_the_edge():
    assert sorted(find_words(["abc", "def"], ["cd", "fa", "cf"])) == ["cf"]


def test_random_1():
    assert sorted(find_words(['cbcb', 'cbba', 'cbda', 'bcca'], ['cd', 'cdbbb'])) == ['cd', 'cdbbb']


def test_random_2():
    assert sorted(find_words(['cdca', 'dcbd'], ['cbcdcd', 'dcdcdc'])) == ['cbcdcd']


def test_random_3():
    assert sorted(find_words(['aacb', 'abcc'], ['bcc', 'cda', 'bcccb'])) == ['bcc']


def test_random_4():
    assert sorted(find_words(['baa', 'bbb'], ['abda', 'abbbaa', 'ba', 'bb', 'dabb'])) == ['ba', 'bb']


def test_random_5():
    assert sorted(find_words(['aa', 'aa', 'bb', 'ba'], ['aaaaaa', 'babaaa'])) == ['babaaa']


def test_random_6():
    assert sorted(find_words(['a', 'a', 'a', 'b'], ['aaaaaa', 'abd', 'ac', 'aaa'])) == ['aaa']


def test_random_7():
    assert sorted(find_words(['bbb', 'bbb'], ['bbbbbb', 'cbb', 'bbbc', 'bbb'])) == ['bbb', 'bbbbbb']


def test_random_8():
    assert sorted(find_words(['db', 'cd', 'cb'], ['dbbd', 'dbdbd', 'bdbd'])) == ['bdbd']


def test_random_9():
    assert sorted(find_words(['baab', 'cabc', 'bccc'], ['aabcb', 'bcb', 'ab'])) == ['aabcb', 'ab', 'bcb']


def test_random_10():
    assert sorted(find_words(['caaa'], ['caaaaa', 'ca', 'ddaa', 'aa'])) == ['aa', 'ca']


def test_random_11():
    assert sorted(find_words(['ab', 'ab'], ['abb', 'dbb', 'abbb'])) == ['abb']


def test_random_12():
    assert sorted(find_words(['dcdc', 'bbad', 'aaad'], ['dcdaba', 'aba'])) == ['aba', 'dcdaba']


def test_random_13():
    assert sorted(find_words(['dbcd', 'bccb', 'ccab'], ['bbacc', 'ccc', 'bc', 'bcb', 'ccccb'])) == ['bbacc', 'bc', 'bcb', 'ccc', 'ccccb']


def test_random_14():
    assert sorted(find_words(['a', 'a', 'c'], ['cda', 'caaac', 'aba', 'ccad'])) == []


def test_random_15():
    assert sorted(find_words(['cb', 'ba', 'cb'], ['bcb', 'abc', 'abcba', 'dabc'])) == ['abc', 'bcb']


def test_random_16():
    assert sorted(find_words(['b', 'b', 'b', 'a'], ['bbb', 'abc', 'dab', 'bbbbbb'])) == ['bbb']


def test_random_17():
    assert sorted(find_words(['bb', 'ba', 'ba'], ['abb', 'bad', 'ca', 'bbad', 'bbbb'])) == ['abb', 'bbbb']


def test_random_18():
    assert sorted(find_words(['abaa', 'bbab', 'baab'], ['cad', 'aacb', 'abb', 'bbbba', 'bbba'])) == ['abb', 'bbba', 'bbbba']


def test_random_19():
    assert sorted(find_words(['bc', 'bc'], ['ccbcb', 'bbcbcc', 'ccbc', 'cbcbcb', 'bbcbb'])) == []


def test_random_20():
    assert sorted(find_words(['ab', 'cb', 'ab'], ['bbbc', 'cc', 'dcc', 'abbcbc'])) == []


def test_random_21():
    assert sorted(find_words(['accb', 'bbab'], ['ccabbb', 'cccc', 'dba', 'bbab'])) == ['bbab']


def test_random_22():
    assert sorted(find_words(['bba', 'aaa', 'bcb'], ['bcb', 'abba', 'abbba'])) == ['abba', 'bcb']


def test_random_23():
    assert sorted(find_words(['bbdb', 'dbcb', 'bbbd', 'dcbd'], ['dd', 'bbcbb', 'add', 'bdbdb'])) == ['bbcbb', 'dd']


def test_random_24():
    assert sorted(find_words(['bab', 'aab'], ['ba', 'cd'])) == ['ba']


def test_random_25():
    assert sorted(find_words(['aa', 'ab', 'ab', 'bb'], ['aab', 'abba', 'bab', 'bbaaa', 'babb'])) == ['aab', 'abba', 'bab', 'babb', 'bbaaa']


def test_every_call_starts_fresh():
    tests = [test_example, test_same_cell_twice, test_one_cell, test_one_inside_another, test_backwards,
             test_not_diagonally, test_found_in_two_places, test_back_after_a_dead_end, test_one_column,
             test_all_the_way_round, test_two_words_share_a_cell, test_same_start_other_ends,
             test_not_enough_of_a_letter, test_not_over_the_edge, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
