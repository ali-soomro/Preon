# Word Break
#
# Return True if the text can be cut into pieces that are all in the list of words. A
# word can be used more than once. Working out the same thing again and again is too
# slow.
#
# "applepenapple" with ["apple", "pen"] -> True
#
# https://leetcode.com/problems/word-break
# Press Cmd+B to run the tests.


def can_split(text, words):
    ok = [True] + [False] * len(text)
    for i in range(1, len(text) + 1):
        ok[i] = any(ok[i - len(w)] and text[i - len(w):i] == w for w in words if len(w) <= i)
    return ok[-1]


# ---- Tests ----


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
