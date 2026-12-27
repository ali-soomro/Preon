# Tests for longest_palindrome.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from longest_palindrome import longest


def test_example():
    assert longest("abccccdd") == 7


def test_one_letter():
    assert longest("a") == 1


def test_all_pairs():
    assert longest("bbcc") == 4


def test_capitals_differ():
    assert longest("Aa") == 1


def test_two_odd_groups():
    assert longest("aaabbb") == 5


def test_all_different():
    assert longest("abcdef") == 1


def test_three_of_a_kind():
    assert longest("ccc") == 3


def test_pairs_and_one():
    assert longest("aabbc") == 5


def test_three_odd_groups():
    assert longest("aaabbbccc") == 7


def test_random_1():
    assert longest('aaba') == 3


def test_random_2():
    assert longest('babbbbaaaabba') == 13


def test_random_3():
    assert longest('cAbabAaabb') == 9


def test_random_4():
    assert longest('AAbAAbabb') == 9


def test_random_5():
    assert longest('baabaabbaaabb') == 13


def test_random_6():
    assert longest('cbcaccaaa') == 9


def test_random_7():
    assert longest('bacAb') == 3


def test_random_8():
    assert longest('acaAccac') == 7


def test_random_9():
    assert longest('abbAcccAAAbaAb') == 13


def test_random_10():
    assert longest('aaaa') == 4


def test_random_11():
    assert longest('aababaaccabbaa') == 14


def test_random_12():
    assert longest('abbabababb') == 10


def test_random_13():
    assert longest('baBcbbcAAaaBbA') == 13


def test_random_14():
    assert longest('abbaaaacbbabbc') == 14


def test_random_15():
    assert longest('BcAaBbabbAAaB') == 9


def test_random_16():
    assert longest('bacbcAaa') == 7


def test_random_17():
    assert longest('bbaabaaccbc') == 11


def test_random_18():
    assert longest('ccbBbcCBBccBB') == 11


def test_random_19():
    assert longest('bbbcb') == 5


def test_random_20():
    assert longest('bac') == 1


def test_random_21():
    assert longest('aabaCCb') == 7


def test_random_22():
    assert longest('baB') == 1


def test_random_23():
    assert longest('bbcbbbcaaac') == 9


def test_random_24():
    assert longest('AaBca') == 3


def test_random_25():
    assert longest('bbAacbbBBBBa') == 11


def test_every_call_starts_fresh():
    tests = [test_example, test_one_letter, test_all_pairs, test_capitals_differ, test_two_odd_groups,
             test_all_different, test_three_of_a_kind, test_pairs_and_one, test_three_odd_groups,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
