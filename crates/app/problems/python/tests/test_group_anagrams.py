# Tests for group_anagrams.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from group_anagrams import group_anagrams


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]


def test_one_word():
    assert groups(group_anagrams(["a"])) == [["a"]]


def test_empty_text():
    assert groups(group_anagrams([""])) == [[""]]


def test_how_often_matters():
    assert groups(group_anagrams(["aab", "abb", "baa"])) == [["aab", "baa"], ["abb"]]


def test_the_same_word_twice():
    assert groups(group_anagrams(["x", "y", "x"])) == [["x", "x"], ["y"]]


def test_nothing_together():
    assert groups(group_anagrams(["ab", "abc", "c"])) == [["ab"], ["abc"], ["c"]]


def test_many_letters():
    assert groups(group_anagrams(["b" * 11 + "c", "b" + "c" * 11])) == [["b" * 11 + "c"], ["b" + "c" * 11]]


def test_other_letters_with_the_same_sum():
    assert groups(group_anagrams(["ad", "bc"])) == [["ad"], ["bc"]]


def test_all_together():
    assert groups(group_anagrams(["abc", "cab", "bca"])) == [["abc", "bca", "cab"]]


def test_two_empty_texts():
    assert groups(group_anagrams(["", "a", ""])) == [["", ""], ["a"]]


def test_the_same_letters_but_more_of_one():
    assert groups(group_anagrams(["ab", "aab", "ba"])) == [["aab"], ["ab", "ba"]]


def test_the_same_length_isnt_enough():
    assert groups(group_anagrams(["abc", "abd", "bad"])) == [["abc"], ["abd", "bad"]]


def test_two_groups_mixed_up():
    assert groups(group_anagrams(["on", "ten", "no", "net"])) == [["net", "ten"], ["no", "on"]]


def test_last_letter_of_the_alphabet():
    assert groups(group_anagrams(["az", "za", "zz"])) == [["az", "za"], ["zz"]]


def test_random_1():
    assert groups(group_anagrams(['aab', 'cc', 'xz', 'b', 'z', 'bc'])) == [['aab'], ['b'], ['bc'], ['cc'], ['xz'], ['z']]


def test_random_2():
    assert groups(group_anagrams(['ba', 'a', 'cba', 'zz', 'cab', 'z', 'c', 'c'])) == [['a'], ['ba'], ['c', 'c'], ['cab', 'cba'], ['z'], ['zz']]


def test_random_3():
    assert groups(group_anagrams(['bc', 'a', 'aa', 'bcc', 'cc', 'b', 'aac', 'cc'])) == [['a'], ['aa'], ['aac'], ['b'], ['bc'], ['bcc'], ['cc', 'cc']]


def test_random_4():
    assert groups(group_anagrams(['a', 'acc', 'bc', 'ca', 'acc', 'bbb', 'y', 'cac'])) == [['a'], ['acc', 'acc', 'cac'], ['bbb'], ['bc'], ['ca'], ['y']]


def test_random_5():
    assert groups(group_anagrams(['a', 'aac', 'bcc', 'x', 'ccb', 'cac'])) == [['a'], ['aac'], ['bcc', 'ccb'], ['cac'], ['x']]


def test_random_6():
    assert groups(group_anagrams(['ab', 'zz', 'c', 'baa'])) == [['ab'], ['baa'], ['c'], ['zz']]


def test_random_7():
    assert groups(group_anagrams(['yx', 'bb', 'xx', 'ac', 'abb'])) == [['abb'], ['ac'], ['bb'], ['xx'], ['yx']]


def test_random_8():
    assert groups(group_anagrams(['ccb', 'c', 'c', 'xy', 'aac', 'xx'])) == [['aac'], ['c', 'c'], ['ccb'], ['xx'], ['xy']]


def test_random_9():
    assert groups(group_anagrams(['ab', 'xyz', 'bcb', 'abb', 'aca', 'yy', 'b', 'cca'])) == [['ab'], ['abb'], ['aca'], ['b'], ['bcb'], ['cca'], ['xyz'], ['yy']]


def test_random_10():
    assert groups(group_anagrams(['bbc', 'bb', 'ab', 'cc'])) == [['ab'], ['bb'], ['bbc'], ['cc']]


def test_random_11():
    assert groups(group_anagrams(['a', 'a', 'y', 'ba', 'zyy', 'cba', 'xxx'])) == [['a', 'a'], ['ba'], ['cba'], ['xxx'], ['y'], ['zyy']]


def test_random_12():
    assert groups(group_anagrams(['ba', 'y', 'yxy'])) == [['ba'], ['y'], ['yxy']]


def test_random_13():
    assert groups(group_anagrams(['bbc', 'cbb', 'cac', 'a', 'yy'])) == [['a'], ['bbc', 'cbb'], ['cac'], ['yy']]


def test_random_14():
    assert groups(group_anagrams(['ba', 'ca', 'bcb', 'aaa', 'bb', 'b', 'a', 'c'])) == [['a'], ['aaa'], ['b'], ['ba'], ['bb'], ['bcb'], ['c'], ['ca']]


def test_random_15():
    assert groups(group_anagrams(['aa', 'bb', 'cb', 'y', 'ac', 'c'])) == [['aa'], ['ac'], ['bb'], ['c'], ['cb'], ['y']]


def test_random_16():
    assert groups(group_anagrams(['a', 'a', 'a', 'ba', 'bbb'])) == [['a', 'a', 'a'], ['ba'], ['bbb']]


def test_random_17():
    assert groups(group_anagrams(['bac', 'cb', 'yx'])) == [['bac'], ['cb'], ['yx']]


def test_random_18():
    assert groups(group_anagrams(['bbc', 'xz', 'c', 'aa', 'aba', 'ab', 'y', 'cbb'])) == [['aa'], ['ab'], ['aba'], ['bbc', 'cbb'], ['c'], ['xz'], ['y']]


def test_random_19():
    assert groups(group_anagrams(['aa', 'bc', 'ba', 'yxx', 'abc', 'yyx'])) == [['aa'], ['abc'], ['ba'], ['bc'], ['yxx'], ['yyx']]


def test_random_20():
    assert groups(group_anagrams(['bac', 'cc', 'aca', 'aca', 'x', 'ab', 'aba'])) == [['ab'], ['aba'], ['aca', 'aca'], ['bac'], ['cc'], ['x']]


def test_random_21():
    assert groups(group_anagrams(['acc', 'bb', 'zxx', 'c', 'b', 'cbb', 'a'])) == [['a'], ['acc'], ['b'], ['bb'], ['c'], ['cbb'], ['zxx']]


def test_random_22():
    assert groups(group_anagrams(['aaa', 'aa', 'zy'])) == [['aa'], ['aaa'], ['zy']]


def test_random_23():
    assert groups(group_anagrams(['cab', 'bb', 'bc', 'ac', 'a'])) == [['a'], ['ac'], ['bb'], ['bc'], ['cab']]


def test_random_24():
    assert groups(group_anagrams(['bca', 'bb', 'cbc', 'aba', 'abc', 'bac', 'bb'])) == [['aba'], ['abc', 'bac', 'bca'], ['bb', 'bb'], ['cbc']]


def test_random_25():
    assert groups(group_anagrams(['c', 'b', 'aaa', 'bc'])) == [['aaa'], ['b'], ['bc'], ['c']]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_word, test_empty_text, test_how_often_matters,
             test_the_same_word_twice, test_nothing_together, test_many_letters,
             test_other_letters_with_the_same_sum, test_all_together, test_two_empty_texts,
             test_the_same_letters_but_more_of_one, test_the_same_length_isnt_enough,
             test_two_groups_mixed_up, test_last_letter_of_the_alphabet, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
