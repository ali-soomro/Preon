# Tests for minimum_window_substring.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from minimum_window_substring import smallest_window


def test_example():
    assert smallest_window("ADOBECODEBANC", "ABC") == "BANC"


def test_all_of_it():
    assert smallest_window("a", "a") == "a"


def test_not_enough():
    assert smallest_window("a", "aa") == ""


def test_twice():
    assert smallest_window("abcdba", "aab") == "abcdba"


def test_at_the_start():
    assert smallest_window("cabxxxxabyyc", "abc") == "cab"


def test_long_text():
    assert smallest_window("a" * 40_000 + "b" + "c" * 40_000, "abc") == "abc"


def test_at_the_end():
    assert smallest_window("aaaxxbaac", "abc") == "baac"


def test_one_letter_missing():
    assert smallest_window("abab", "abc") == ""


def test_capitals_differ():
    assert smallest_window("aAbB", "AB") == "AbB"


def test_order_doesnt_matter():
    assert smallest_window("xxcbaxx", "abc") == "cba"


def test_three_times():
    assert smallest_window("abaabaaab", "aaa") == "aaa"


def test_extra_letters_inside():
    assert smallest_window("axxbxa", "ba") == "bxa"


def test_random_1():
    assert smallest_window('BBBABAB', 'BC') == ''


def test_random_2():
    assert smallest_window('ABBAB', 'ABC') == ''


def test_random_3():
    assert smallest_window('CDABADCABDBCDA', 'DCAA') == 'ADCA'


def test_random_4():
    assert smallest_window('ACABACCBBAABAC', 'DA') == ''


def test_random_5():
    assert smallest_window('DBCDAAABCD', 'AB') == 'AB'


def test_random_6():
    assert smallest_window('BCCCCAABBB', 'ABAA') == ''


def test_random_7():
    assert smallest_window('BAAAAAABBBBAAA', 'C') == ''


def test_random_8():
    assert smallest_window('BACDBACCABDAB', 'AD') == 'DA'


def test_random_9():
    assert smallest_window('CBDDAAC', 'CB') == 'CB'


def test_random_10():
    assert smallest_window('ABBBBB', 'A') == 'A'


def test_random_11():
    assert smallest_window('ACACDCDBDBDDC', 'ADC') == 'ACD'


def test_random_12():
    assert smallest_window('ABBADCCCB', 'DAC') == 'ADC'


def test_random_13():
    assert smallest_window('BBABACBACAB', 'ABCB') == 'BACB'


def test_random_14():
    assert smallest_window('CADBADDC', 'AC') == 'CA'


def test_random_15():
    assert smallest_window('DAACDDBDDCDC', 'DCCC') == 'CDDBDDCDC'


def test_random_16():
    assert smallest_window('BCDACADABCA', 'CD') == 'CD'


def test_random_17():
    assert smallest_window('CBCABC', 'CBB') == 'BCAB'


def test_random_18():
    assert smallest_window('DCBDBADBBB', 'DBCA') == 'CBDBA'


def test_random_19():
    assert smallest_window('BDBDCCA', 'CDCD') == 'DBDCC'


def test_random_20():
    assert smallest_window('DDDCBAC', 'DBA') == 'DCBA'


def test_random_21():
    assert smallest_window('BBBCAAABA', 'AACA') == 'CAAA'


def test_random_22():
    assert smallest_window('DBCA', 'DC') == 'DBC'


def test_random_23():
    assert smallest_window('AAADBADBCBB', 'DDAA') == 'ADBAD'


def test_random_24():
    assert smallest_window('BDBBA', 'D') == 'D'


def test_random_25():
    assert smallest_window('ACAAAACBBA', 'CCAB') == 'CAAAACB'


def test_every_call_starts_fresh():
    tests = [test_example, test_all_of_it, test_not_enough, test_twice, test_at_the_start,
             test_at_the_end, test_one_letter_missing, test_capitals_differ, test_order_doesnt_matter,
             test_three_times, test_extra_letters_inside, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
