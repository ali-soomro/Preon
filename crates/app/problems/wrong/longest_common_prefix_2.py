# Longest Common Prefix
#
# Return the longest start that all the words share. It's an empty text if they don't
# share any.
#
# ["flower", "flow", "flight"] -> "fl"
#
# https://leetcode.com/problems/longest-common-prefix
# Press Cmd+B to run the tests.


def common_prefix(words):
    i = 0
    while i < min(map(len, words[:2])) and words[0][i] == words[1][i]: i += 1
    return words[0][:i]


# ---- Tests ----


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
