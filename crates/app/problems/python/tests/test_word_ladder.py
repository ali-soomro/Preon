# Tests for word_ladder.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from word_ladder import ladder


def test_example():
    assert ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5


def test_end_not_in_the_list():
    assert ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0


def test_one_change():
    assert ladder("a", "c", ["a", "b", "c"]) == 2


def test_no_route():
    assert ladder("abc", "xyz", ["abd", "xyz"]) == 0


def test_shortest_not_first():
    assert ladder("aa", "bb", ["ac", "cc", "cb", "ab", "bb"]) == 3


def test_places_matter():
    assert ladder("ab", "ca", ["ca"]) == 0


def test_a_step_away_first():
    assert ladder("bca", "bbc", ["aca", "acb", "bcb", "acc", "abc", "bbc"]) == 5


def test_begin_is_in_the_list_too():
    assert ladder("ab", "cd", ["ab", "cb", "cd"]) == 3


def test_only_the_end_in_the_list():
    assert ladder("cat", "cot", ["cot"]) == 2


def test_two_letters_at_once():
    assert ladder("aa", "bb", ["bb"]) == 0


def test_goes_round_in_circles():
    assert ladder("aa", "zz", ["ab", "bb", "ba", "zz"]) == 0


def test_one_away_but_not_in_the_list():
    assert ladder("cat", "cot", ["cab", "cob"]) == 0


def test_a_detour_is_needed():
    assert ladder("aa", "bb", ["ac", "cc", "bc", "bb"]) == 4


def test_two_routes_of_different_lengths():
    assert ladder("aaa", "bbb", ["caa", "cba", "cbb", "baa", "bba", "bbb"]) == 4


def test_random_1():
    assert ladder('bcb', 'ccc', ['bcc', 'ccc', 'cbc', 'caa', 'cac', 'aca', 'ccb', 'bbc', 'aba', 'bca']) == 3


def test_random_2():
    assert ladder('ccc', 'bac', ['aaa', 'bab', 'bcc', 'cac', 'cab', 'bac']) == 3


def test_random_3():
    assert ladder('cca', 'aba', ['baa', 'aba', 'bcb', 'aac', 'cab', 'cbc']) == 0


def test_random_4():
    assert ladder('abb', 'aaa', ['cbb', 'aaa', 'cca', 'ccc', 'bcc', 'aab', 'acb', 'baa']) == 3


def test_random_5():
    assert ladder('ccc', 'bac', ['acb', 'caa', 'bac', 'ccb', 'acc', 'cab', 'abc', 'aab', 'cba']) == 0


def test_random_6():
    assert ladder('cba', 'bcc', ['bcb', 'bcc', 'aac', 'bba', 'caa', 'bab', 'acc', 'aaa']) == 6


def test_random_7():
    assert ladder('baa', 'bac', ['aba', 'bba', 'aaa', 'bac', 'abb', 'bcb']) == 2


def test_random_8():
    assert ladder('baa', 'acc', ['abb', 'acc', 'cbb', 'bcc', 'bac']) == 4


def test_random_9():
    assert ladder('cbc', 'abb', ['abb', 'bca', 'cbb', 'bbc', 'cac', 'baa']) == 3


def test_random_10():
    assert ladder('aba', 'abc', ['bcb', 'bab', 'ccc', 'bac', 'bcc']) == 0


def test_random_11():
    assert ladder('bbb', 'abc', ['aaa', 'cba', 'abc', 'abb', 'bbb', 'bbc', 'cab', 'baa']) == 3


def test_random_12():
    assert ladder('aba', 'cac', ['cac', 'acc', 'bcc', 'cab', 'aac', 'bca']) == 0


def test_random_13():
    assert ladder('acc', 'aac', ['aca', 'bcb', 'abb', 'cab', 'aac', 'caa']) == 2


def test_random_14():
    assert ladder('cbb', 'cab', ['aba', 'bbb', 'bab', 'cbc', 'cab']) == 2


def test_random_15():
    assert ladder('cab', 'caa', ['caa', 'cca', 'bcb', 'bac', 'acc']) == 2


def test_random_16():
    assert ladder('ccb', 'aac', ['bba', 'aca', 'bbb', 'cca', 'aac', 'aaa', 'bcb']) == 5


def test_random_17():
    assert ladder('cbb', 'baa', ['aba', 'cab', 'baa', 'bcb', 'aac']) == 0


def test_random_18():
    assert ladder('ccb', 'aba', ['cac', 'ccc', 'abb', 'bac', 'bcc', 'aaa', 'cca', 'cbb', 'acb', 'aba']) == 4


def test_random_19():
    assert ladder('bcc', 'acc', ['aba', 'cab', 'aca', 'acc', 'bba']) == 2


def test_random_20():
    assert ladder('bcc', 'cab', ['caa', 'bac', 'aac', 'aaa', 'acb', 'cab', 'cac', 'bcc']) == 4


def test_random_21():
    assert ladder('cca', 'baa', ['cbb', 'aab', 'bcc', 'acb', 'aba', 'ccc', 'baa', 'bab', 'cab', 'cba']) == 6


def test_random_22():
    assert ladder('cbb', 'acc', ['bcb', 'acc', 'ccb', 'acb', 'baa']) == 4


def test_random_23():
    assert ladder('bab', 'aca', ['aaa', 'aca', 'acb', 'abb', 'bbb', 'bcc', 'bbc']) == 5


def test_random_24():
    assert ladder('bac', 'ccb', ['aaa', 'ccb', 'ccc', 'bcb', 'bab']) == 4


def test_random_25():
    assert ladder('baa', 'cbb', ['ccb', 'cbb', 'aac', 'aab', 'bab', 'abb', 'bcb']) == 5


def test_every_call_starts_fresh():
    assert ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    assert ladder('cba', 'bcc', ['bcb', 'bcc', 'aac', 'bba', 'caa', 'bab', 'acc', 'aaa']) == 6
    assert ladder("a", "c", ["a", "b", "c"]) == 2
    assert ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
    assert ladder("aa", "bb", ["ac", "cc", "cb", "ab", "bb"]) == 3
    assert ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    assert ladder('cba', 'bcc', ['bcb', 'bcc', 'aac', 'bba', 'caa', 'bab', 'acc', 'aaa']) == 6
