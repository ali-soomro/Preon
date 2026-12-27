# Tests for longest_common_prefix.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from longest_common_prefix import common_prefix


def test_example():
    assert common_prefix(["flower", "flow", "flight"]) == "fl"


def test_nothing_shared():
    assert common_prefix(["dog", "racecar", "car"]) == ""


def test_one_word():
    assert common_prefix(["alone"]) == "alone"


def test_first_is_shortest():
    assert common_prefix(["a", "ab"]) == "a"


def test_second_is_shortest():
    assert common_prefix(["interview", "inter", "internet"]) == "inter"


def test_an_empty_word():
    assert common_prefix(["", "b"]) == ""


def test_only_the_start_counts():
    assert common_prefix(["cir", "car"]) == "c"


def test_last_one_differs():
    assert common_prefix(["same", "same", "some"]) == "s"


def test_the_middle_one_differs():
    assert common_prefix(["ab", "x", "abc"]) == ""


def test_the_middle_length_differs():
    assert common_prefix(["abc", "a", "bb"]) == ""


def test_all_equal():
    assert common_prefix(["same", "same", "same"]) == "same"


def test_growing():
    assert common_prefix(["ab", "abc", "abcd"]) == "ab"


def test_shrinking():
    assert common_prefix(["abcd", "abc", "ab"]) == "ab"


def test_an_empty_word_at_the_end():
    assert common_prefix(["abc", "abd", ""]) == ""


def test_capitals_differ():
    assert common_prefix(["Hello", "hello"]) == ""


def test_only_the_end_is_shared():
    assert common_prefix(["xab", "yab"]) == ""


def test_random_1():
    assert common_prefix(['baaaab', 'baabb', 'baac', 'baa']) == 'baa'


def test_random_2():
    assert common_prefix(['accaaa', 'acccb', 'accc']) == 'acc'


def test_random_3():
    assert common_prefix(['ca', 'cbb', 'ca', 'c']) == 'c'


def test_random_4():
    assert common_prefix(['cc', 'cbb', 'cac']) == 'c'


def test_random_5():
    assert common_prefix(['acaaca', 'acaac']) == 'acaac'


def test_random_6():
    assert common_prefix(['b', 'c', 'bab', 'b']) == ''


def test_random_7():
    assert common_prefix(['caabbca', 'caabca', 'caabcbb']) == 'caab'


def test_random_8():
    assert common_prefix(['abca', 'a', 'aa']) == 'a'


def test_random_9():
    assert common_prefix(['cbc', 'cbbbc', 'cbcbc', 'cbab', 'cbbc']) == 'cb'


def test_random_10():
    assert common_prefix(['bbcabc', 'bbcac']) == 'bbca'


def test_random_11():
    assert common_prefix(['caac', 'caaaa', 'caabbc', 'caaaba', 'caa']) == 'caa'


def test_random_12():
    assert common_prefix(['a', 'aabc', 'accc', 'a', 'aa']) == 'a'


def test_random_13():
    assert common_prefix(['aacaaa', 'aacaccb']) == 'aaca'


def test_random_14():
    assert common_prefix(['aa', 'aca', 'a', 'aac', 'aaaa']) == 'a'


def test_random_15():
    assert common_prefix(['cbbb', 'cb', 'cca']) == 'c'


def test_random_16():
    assert common_prefix(['bbab', 'bbab', 'bbabab']) == 'bbab'


def test_random_17():
    assert common_prefix(['abaabab', 'abaaccc', 'abaabb', 'abaacca']) == 'abaa'


def test_random_18():
    assert common_prefix(['a', 'ab']) == 'a'


def test_random_19():
    assert common_prefix(['bcac', 'b']) == 'b'


def test_random_20():
    assert common_prefix(['a', 'abca', 'a']) == 'a'


def test_random_21():
    assert common_prefix(['ccbbbba', 'ccbbb', 'ccbb', 'ccbbbc']) == 'ccbb'


def test_random_22():
    assert common_prefix(['bcb', 'bcab', 'bccaa']) == 'bc'


def test_random_23():
    assert common_prefix(['cb', 'cbbb', 'cbabc', 'cbca']) == 'cb'


def test_random_24():
    assert common_prefix(['babac', 'baba', 'babac']) == 'baba'


def test_random_25():
    assert common_prefix(['ba', 'acb', '', 'a', 'c']) == ''


def test_every_call_starts_fresh():
    tests = [test_example, test_nothing_shared, test_one_word, test_first_is_shortest,
             test_second_is_shortest, test_an_empty_word, test_only_the_start_counts,
             test_last_one_differs, test_the_middle_one_differs, test_the_middle_length_differs,
             test_all_equal, test_growing, test_shrinking, test_an_empty_word_at_the_end,
             test_capitals_differ, test_only_the_end_is_shared, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
