# Isomorphic Strings
#
# Both texts have the same length. Return True if you can get the second by swapping
# each letter of the first for another one: the same letter always becomes the same
# letter, and two different letters never become the same. A letter may stay as it is.
#
# "egg" and "add" -> True, but "foo" and "bar" -> False
#
# https://leetcode.com/problems/isomorphic-strings
# Press Cmd+B to run the tests.


def same_shape(a,b):
    from collections import Counter
    return sorted(Counter(a).values())==sorted(Counter(b).values())


# ---- Tests ----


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
