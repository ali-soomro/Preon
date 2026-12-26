# Valid Anagram
#
# Return True if the second text uses exactly the same letters as the first, the same
# number of times, in any order. It must be quick for long texts too.
#
# "anagram" and "nagaram" -> True
#
# https://leetcode.com/problems/valid-anagram
# Press Cmd+B to run the tests.


def is_anagram(first, second):
    for c in first:
        if c not in second: return False
        second = second.replace(c, "", 1)
    return not second


# ---- Tests ----


def test_example():
    assert is_anagram("anagram", "nagaram") == True


def test_other_letters():
    assert is_anagram("rat", "car") == False


def test_different_counts():
    assert is_anagram("aacc", "ccac") == False


def test_different_lengths():
    assert is_anagram("ab", "a") == False


def test_same_text():
    assert is_anagram("x", "x") == True


def test_long_text():
    assert is_anagram("ab" * 50_000, "b" * 50_000 + "a" * 50_000) == True


def test_one_letter_more():
    assert is_anagram("a", "ab") == False


def test_other_letters_with_the_same_sum():
    assert is_anagram("ad", "bc") == False
