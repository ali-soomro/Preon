# Tests for isomorphic_strings.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from isomorphic_strings import same_shape


def test_example():
    assert same_shape("egg", "add") == True


def test_one_becomes_two():
    assert same_shape("foo", "bar") == False


def test_longer():
    assert same_shape("paper", "title") == True


def test_two_become_one():
    assert same_shape("badc", "baba") == False


def test_two_become_one_short():
    assert same_shape("ab", "aa") == False


def test_unchanged():
    assert same_shape("a", "a") == True


def test_swapped():
    assert same_shape("ab", "ba") == True


def test_other_places():
    assert same_shape("aab", "abb") == False


def test_one_letter_changes():
    assert same_shape("a", "b") == True


def test_all_equal():
    assert same_shape("aaa", "zzz") == True


def test_in_a_circle():
    assert same_shape("abc", "bca") == True


def test_one_becomes_two_at_the_end():
    assert same_shape("abca", "xyzz") == False


def test_two_become_one_at_the_end():
    assert same_shape("abcd", "xyzx") == False


def test_digits_and_letters():
    assert same_shape("a1a2", "2b2a") == True


def test_the_same_letters_in_other_places():
    assert same_shape("abab", "abba") == False


def test_random_1():
    assert same_shape('dccdb', 'dxxdc') == True


def test_random_2():
    assert same_shape('bbda', 'bbxa') == True


def test_random_3():
    assert same_shape('cbaabcb', 'ydccddd') == False


def test_random_4():
    assert same_shape('baa', 'dxx') == True


def test_random_5():
    assert same_shape('aaa', 'xxx') == True


def test_random_6():
    assert same_shape('cdaabdc', 'xyaadyx') == True


def test_random_7():
    assert same_shape('cacc', 'zaza') == False


def test_random_8():
    assert same_shape('bddc', 'xccy') == True


def test_random_9():
    assert same_shape('bbdabb', 'bbbabb') == False


def test_random_10():
    assert same_shape('dacb', 'xdcd') == False


def test_random_11():
    assert same_shape('bcbd', 'ybyx') == True


def test_random_12():
    assert same_shape('bdbd', 'dxdx') == True


def test_random_13():
    assert same_shape('caadcd', 'ayyaba') == False


def test_random_14():
    assert same_shape('adddaab', 'ydddyyd') == False


def test_random_15():
    assert same_shape('adbcdc', 'dyxaya') == True


def test_random_16():
    assert same_shape('bad', 'cbd') == True


def test_random_17():
    assert same_shape('acb', 'acc') == False


def test_random_18():
    assert same_shape('bbbacdb', 'dddbzdd') == False


def test_random_19():
    assert same_shape('ddad', 'cddc') == False


def test_random_20():
    assert same_shape('bbddd', 'xxddd') == True


def test_random_21():
    assert same_shape('dbddab', 'bzbbxz') == True


def test_random_22():
    assert same_shape('abbdc', 'dxxca') == True


def test_random_23():
    assert same_shape('adaab', 'xxxxa') == False


def test_random_24():
    assert same_shape('ddad', 'cxxc') == False


def test_random_25():
    assert same_shape('dcdca', 'azyzy') == False


def test_every_call_starts_fresh():
    tests = [test_example, test_one_becomes_two, test_longer, test_two_become_one,
             test_two_become_one_short, test_unchanged, test_swapped, test_other_places,
             test_one_letter_changes, test_all_equal, test_in_a_circle, test_one_becomes_two_at_the_end,
             test_two_become_one_at_the_end, test_digits_and_letters,
             test_the_same_letters_in_other_places, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
