# Tests for substring_with_concatenation_of_all_words.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from substring_with_concatenation_of_all_words import find_all_words


def test_example():
    assert sorted(find_all_words("barfoothefoobarman", ["foo", "bar"])) == [0, 9]


def test_one_word_too_few():
    assert sorted(find_all_words("wordgoodgoodgoodbestword", ["word", "good", "best", "word"])) == []


def test_overlapping():
    assert sorted(find_all_words("barfoofoobarthefoobarman", ["bar", "foo", "the"])) == [6, 9, 12]


def test_the_same_word_twice():
    assert sorted(find_all_words("ababab", ["ab", "ab"])) == [0, 2]


def test_any_position():
    assert sorted(find_all_words("xabcd", ["cd", "ab"])) == [1]


def test_one_letter_words():
    assert sorted(find_all_words("aaa", ["a", "a"])) == [0, 1]


def test_text_too_short():
    assert sorted(find_all_words("ab", ["ab", "cd"])) == []


def test_long_text():
    assert sorted(find_all_words("a" * 40_000, ["a"] * 20_000)) == list(range(20_001))


def test_after_a_repeated_word():
    assert sorted(find_all_words("abac", ["a", "b", "c"])) == [1]


def test_only_one_word():
    assert sorted(find_all_words("abcabc", ["abc"])) == [0, 3]


def test_all_of_the_text():
    assert sorted(find_all_words("cdab", ["ab", "cd"])) == [0]


def test_three_equal_words():
    assert sorted(find_all_words("aaaaaaaa", ["aa", "aa", "aa"])) == [0, 1, 2]


def test_a_letter_in_between():
    assert sorted(find_all_words("abxcd", ["ab", "cd"])) == []


def test_once_instead_of_twice():
    assert sorted(find_all_words("abcdab", ["ab", "ab"])) == []


def test_in_a_longer_text():
    assert sorted(find_all_words("lingmindraboofooowingdingbarrwingmonkeypoundcake", ["fooo", "barr", "wing", "ding", "wing"])) == [13]


def test_random_1():
    assert sorted(find_all_words('aaabbbabaabb', ['ab', 'bb', 'aa'])) == [0, 4, 6]


def test_random_2():
    assert sorted(find_all_words('abbbacbbabbbaba', ['b', 'a', 'b'])) == [0, 2, 6, 7, 8, 10, 11]


def test_random_3():
    assert sorted(find_all_words('aaabababbababac', ['bab', 'aba'])) == [2, 8]


def test_random_4():
    assert sorted(find_all_words('abaaaaaaaabaaccaaabaa', ['aaa', 'baa'])) == [1, 7, 15]


def test_random_5():
    assert sorted(find_all_words('cbbaabaababbaabbbaabaa', ['aba', 'bba'])) == [1, 7, 15]


def test_random_6():
    assert sorted(find_all_words('cbaabaabba', ['a', 'b'])) == [1, 3, 4, 6, 8]


def test_random_7():
    assert sorted(find_all_words('cbbbabbbb', ['b', 'b', 'b'])) == [1, 5, 6]


def test_random_8():
    assert sorted(find_all_words('baababaabaa', ['a', 'b'])) == [0, 2, 3, 4, 5, 7, 8]


def test_random_9():
    assert sorted(find_all_words('bbbabbbacbbababbabbbaba', ['bb', 'ba', 'ba'])) == [2, 10, 15, 17]


def test_random_10():
    assert sorted(find_all_words('acaaabbb', ['aa', 'bb', 'ab'])) == [2]


def test_random_11():
    assert sorted(find_all_words('aaaabbbababbbabaaa', ['abb', 'bab', 'aaa'])) == [0, 9]


def test_random_12():
    assert sorted(find_all_words('ababaabbaaabaaabac', ['ab', 'aa'])) == [2, 8, 10, 12]


def test_random_13():
    assert sorted(find_all_words('cbabbbbacbbaabbaabbbbaac', ['abb', 'bba'])) == [2, 9, 13, 16]


def test_random_14():
    assert sorted(find_all_words('ccbbabc', ['ab', 'bb'])) == [2]


def test_random_15():
    assert sorted(find_all_words('bbababaaabab', ['aba', 'aab', 'bab'])) == [1]


def test_random_16():
    assert sorted(find_all_words('bbbcb', ['b', 'b', 'b'])) == [0]


def test_random_17():
    assert sorted(find_all_words('cabababababababbcabababab', ['ab', 'ab', 'ab'])) == [1, 3, 5, 7, 9, 17, 19]


def test_random_18():
    assert sorted(find_all_words('cbaaaabaaba', ['a', 'a'])) == [2, 3, 4, 7]


def test_random_19():
    assert sorted(find_all_words('cbbbbbabbbbbbbbbc', ['bb', 'bb'])) == [1, 2, 7, 8, 9, 10, 11, 12]


def test_random_20():
    assert sorted(find_all_words('cbabbcab', ['b', 'a'])) == [1, 2, 6]


def test_random_21():
    assert sorted(find_all_words('bbbaab', ['a', 'b'])) == [2, 4]


def test_random_22():
    assert sorted(find_all_words('baaabaaabaaab', ['ba', 'aa'])) == [0, 2, 4, 6, 8]


def test_random_23():
    assert sorted(find_all_words('cbaa', ['a', 'a'])) == [2]


def test_random_24():
    assert sorted(find_all_words('baaaaaaaaaaac', ['a', 'a', 'a'])) == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_random_25():
    assert sorted(find_all_words('baaaab', ['baa', 'aab'])) == [0]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_word_too_few, test_overlapping, test_the_same_word_twice,
             test_any_position, test_one_letter_words, test_text_too_short, test_after_a_repeated_word,
             test_only_one_word, test_all_of_the_text, test_three_equal_words, test_a_letter_in_between,
             test_once_instead_of_twice, test_in_a_longer_text, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
