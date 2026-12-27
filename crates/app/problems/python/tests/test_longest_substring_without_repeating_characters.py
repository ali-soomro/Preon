# Tests for longest_substring_without_repeating_characters.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from longest_substring_without_repeating_characters import longest


def test_example():
    assert longest("abcabcbb") == 3


def test_all_the_same():
    assert longest("bbbbb") == 1


def test_must_be_unbroken():
    assert longest("pwwkew") == 3


def test_empty():
    assert longest("") == 0


def test_repeat_far_back():
    assert longest("abba") == 2


def test_spaces_and_symbols():
    assert longest("a b!a") == 4


def test_long_text():
    text = "".join(chr(200 + i) for i in range(7_000)) * 8
    assert longest(text) == 7_000


def test_part_can_stay():
    assert longest("dvdf") == 3


def test_one_character():
    assert longest("z") == 1


def test_no_repeats():
    assert longest("abcdef") == 6


def test_longest_at_the_end():
    assert longest("aabcd") == 4


def test_capitals_differ():
    assert longest("aAbB") == 4


def test_digits():
    assert longest("0120123") == 4


def test_random_1():
    assert longest('abaaabbababbaa') == 2


def test_random_2():
    assert longest('ccabc') == 3


def test_random_3():
    assert longest('cbdbaacc') == 3


def test_random_4():
    assert longest('accbbccbcacac') == 3


def test_random_5():
    assert longest('eaeb') == 3


def test_random_6():
    assert longest('abbbaaaaba') == 2


def test_random_7():
    assert longest('aabaaaaabaaaab') == 2


def test_random_8():
    assert longest('eed') == 2


def test_random_9():
    assert longest('ccbab') == 3


def test_random_10():
    assert longest('eecbffbbef') == 4


def test_random_11():
    assert longest('bcaddbcddeaddb') == 4


def test_random_12():
    assert longest('dacccaed') == 4


def test_random_13():
    assert longest('baa') == 2


def test_random_14():
    assert longest('dbabadbcada') == 4


def test_random_15():
    assert longest('caceddebdaaab') == 4


def test_random_16():
    assert longest('eabaebabdece') == 5


def test_random_17():
    assert longest('fcfcfbecd') == 5


def test_random_18():
    assert longest('abefadfefcde') == 5


def test_random_19():
    assert longest('fff') == 1


def test_random_20():
    assert longest('cdcdccadebbdc') == 5


def test_random_21():
    assert longest('aaaa') == 1


def test_random_22():
    assert longest('bbeadacbecdd') == 5


def test_random_23():
    assert longest('bbb') == 1


def test_random_24():
    assert longest('aaa') == 1


def test_random_25():
    assert longest('ecdcdfabeecc') == 6


def test_every_call_starts_fresh():
    tests = [test_example, test_all_the_same, test_must_be_unbroken, test_empty, test_repeat_far_back,
             test_spaces_and_symbols, test_part_can_stay, test_one_character, test_no_repeats,
             test_longest_at_the_end, test_capitals_differ, test_digits, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
