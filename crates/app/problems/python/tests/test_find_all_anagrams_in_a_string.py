# Tests for find_all_anagrams_in_a_string.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from find_all_anagrams_in_a_string import find_anagrams


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(find_anagrams("cbaebabacd", "abc")) == [0, 6]


def test_overlapping():
    assert plain(find_anagrams("abab", "ab")) == [0, 1, 2]


def test_none():
    assert plain(find_anagrams("hello", "xyz")) == []


def test_word_is_longer():
    assert plain(find_anagrams("a", "ab")) == []


def test_repeated_letter():
    assert plain(find_anagrams("baa", "aa")) == [1]


def test_long_text():
    assert plain(find_anagrams("ab" * 30_000, "ab" * 10_000)) == list(range(40_001))


def test_how_often_matters():
    assert plain(find_anagrams("accbb", "bbc")) == [2]


def test_same_length():
    assert plain(find_anagrams("ba", "ab")) == [0]


def test_one_letter():
    assert plain(find_anagrams("abca", "a")) == [0, 3]


def test_all_equal():
    assert plain(find_anagrams("aaaa", "aa")) == [0, 1, 2]


def test_only_at_the_end():
    assert plain(find_anagrams("xxxabc", "cab")) == [3]


def test_one_letter_too_many():
    assert plain(find_anagrams("aabc", "abcc")) == []


def test_broken_by_another_letter():
    assert plain(find_anagrams("abxba", "ab")) == [0, 3]


def test_random_1():
    assert plain(find_anagrams('bbbbaaa', 'ab')) == [3]


def test_random_2():
    assert plain(find_anagrams('cbacaaabbaaaa', 'bac')) == [0, 1]


def test_random_3():
    assert plain(find_anagrams('ccbcbcbc', 'ab')) == []


def test_random_4():
    assert plain(find_anagrams('bcabbbaaaacab', 'a')) == [2, 6, 7, 8, 9, 11]


def test_random_5():
    assert plain(find_anagrams('bbabab', 'ba')) == [1, 2, 3, 4]


def test_random_6():
    assert plain(find_anagrams('babbbb', 'b')) == [0, 2, 3, 4, 5]


def test_random_7():
    assert plain(find_anagrams('aabaaccaca', 'aa')) == [0, 3]


def test_random_8():
    assert plain(find_anagrams('aabaccbccbbbbb', 'aab')) == [0, 1]


def test_random_9():
    assert plain(find_anagrams('bbbaaba', 'bac')) == []


def test_random_10():
    assert plain(find_anagrams('abbaabbaba', 'b')) == [1, 2, 5, 6, 8]


def test_random_11():
    assert plain(find_anagrams('acbca', 'aca')) == []


def test_random_12():
    assert plain(find_anagrams('cbaa', 'ab')) == [1]


def test_random_13():
    assert plain(find_anagrams('bbaaacba', 'bc')) == [5]


def test_random_14():
    assert plain(find_anagrams('ccbaaabaccaaca', 'b')) == [2, 6]


def test_random_15():
    assert plain(find_anagrams('ccbbababcacaa', 'cb')) == [1, 7]


def test_random_16():
    assert plain(find_anagrams('aaabbba', 'cc')) == []


def test_random_17():
    assert plain(find_anagrams('abcb', 'bcb')) == [1]


def test_random_18():
    assert plain(find_anagrams('bbaccbbc', 'b')) == [0, 1, 5, 6]


def test_random_19():
    assert plain(find_anagrams('abbbbb', 'ab')) == [0]


def test_random_20():
    assert plain(find_anagrams('aabaa', 'b')) == [2]


def test_random_21():
    assert plain(find_anagrams('bababacb', 'a')) == [1, 3, 5]


def test_random_22():
    assert plain(find_anagrams('cccbabaabccaa', 'bac')) == [2, 7]


def test_random_23():
    assert plain(find_anagrams('aaabb', 'abc')) == []


def test_random_24():
    assert plain(find_anagrams('aabaccaac', 'cac')) == [3, 4]


def test_random_25():
    assert plain(find_anagrams('bbbaaba', 'ba')) == [2, 4, 5]


def test_every_call_starts_fresh():
    tests = [test_example, test_overlapping, test_none, test_word_is_longer, test_repeated_letter,
             test_how_often_matters, test_same_length, test_one_letter, test_all_equal,
             test_only_at_the_end, test_one_letter_too_many, test_broken_by_another_letter,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
