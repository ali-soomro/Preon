# Tests for word_break.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from word_break import can_split


def test_example():
    assert can_split("applepenapple", ["apple", "pen"]) == True


def test_two_words():
    assert can_split("leetcode", ["leet", "code"]) == True


def test_something_left_over():
    assert can_split("catsandog", ["cats", "dog", "sand", "and", "cat"]) == False


def test_longest_first_is_wrong():
    assert can_split("aaaaaa", ["aaaa", "aaa"]) == True


def test_first_choice_is_wrong():
    assert can_split("abcd", ["a", "abc", "b", "cd"]) == True


def test_not_quite():
    assert can_split("ab", ["a"]) == False


def test_long_text():
    assert can_split("a" * 150 + "b", ["a", "aa", "aaa", "aaaa"]) == False


def test_the_shortest_isnt_best():
    assert can_split("abcd", ["a", "abc", "d"]) == True


def test_rest_doesnt_join_up():
    assert can_split("aabb", ["ab"]) == False


def test_one_word():
    assert can_split("a", ["a"]) == True


def test_word_is_longer_than_the_text():
    assert can_split("ab", ["abc"]) == False


def test_only_the_start_fits():
    assert can_split("catsx", ["cat", "cats", "s"]) == False


def test_only_the_end_fits():
    assert can_split("xcat", ["cat"]) == False


def test_pieces_overlap():
    assert can_split("abc", ["ab", "bc"]) == False


def test_the_first_text_with_a_shorter_word():
    assert can_split("leetcode", ["leet", "cod"]) == False


def test_same_word_again_and_again():
    assert can_split("abababab", ["ab"]) == True


def test_random_1():
    assert can_split('baba', ['ba', 'b']) == True


def test_random_2():
    assert can_split('cbccbccbccbccb', ['cb', 'cbc']) == True


def test_random_3():
    assert can_split('ccabbcb', ['ab', 'c', 'bcb']) == True


def test_random_4():
    assert can_split('bcabcaac', ['bca', 'ac']) == True


def test_random_5():
    assert can_split('acacbca', ['ca', 'ac', 'bbc', 'c', 'b']) == True


def test_random_6():
    assert can_split('cccc', ['acc', 'c']) == True


def test_random_7():
    assert can_split('ccccaaa', ['aaa', 'cb', 'bb', 'b', 'cc']) == True


def test_random_8():
    assert can_split('abcbbacbacca', ['cca', 'a', 'cba', 'aba', 'abc']) == False


def test_random_9():
    assert can_split('bcbcbb', ['cbc', 'ab', 'b']) == True


def test_random_10():
    assert can_split('babaccabccc', ['abc', 'c', 'bab', 'acc', 'cc']) == True


def test_random_11():
    assert can_split('acc', ['c', 'baa', 'a', 'cb']) == True


def test_random_12():
    assert can_split('aacaabcaacabc', ['ba', 'b', 'abc', 'a', 'aac']) == True


def test_random_13():
    assert can_split('bcbcbaa', ['caa', 'bc', 'c', 'aaa', 'ba']) == False


def test_random_14():
    assert can_split('bcbcbbabba', ['bba', 'c', 'bcb']) == True


def test_random_15():
    assert can_split('aabaab', ['aab', 'b', 'ca']) == True


def test_random_16():
    assert can_split('bbcbbcabca', ['bbb', 'b', 'bca']) == False


def test_random_17():
    assert can_split('aacbbb', ['bbb', 'a', 'ccc', 'aa']) == False


def test_random_18():
    assert can_split('aaacb', ['aaa', 'ab']) == False


def test_random_19():
    assert can_split('bbbcbbbb', ['bbb', 'b']) == False


def test_random_20():
    assert can_split('cacbcac', ['c', 'bca']) == False


def test_random_21():
    assert can_split('bcbcbaab', ['cb', 'bab', 'b', 'bba', 'ac']) == False


def test_random_22():
    assert can_split('bbacbbbbc', ['bac', 'b']) == False


def test_random_23():
    assert can_split('bbccab', ['ca', 'bbc', 'c']) == False


def test_random_24():
    assert can_split('baaac', ['ba', 'a', 'baa', 'b', 'cc']) == False


def test_random_25():
    assert can_split('bc', ['ccc', 'c', 'bca']) == False


def test_every_call_starts_fresh():
    tests = [test_example, test_two_words, test_something_left_over, test_longest_first_is_wrong,
             test_first_choice_is_wrong, test_not_quite, test_the_shortest_isnt_best,
             test_rest_doesnt_join_up, test_one_word, test_word_is_longer_than_the_text,
             test_only_the_start_fits, test_only_the_end_fits, test_pieces_overlap,
             test_the_first_text_with_a_shorter_word, test_same_word_again_and_again, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
