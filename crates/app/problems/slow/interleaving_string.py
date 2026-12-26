# Interleaving String
#
# Return True if the text can be made by weaving the other two together: it uses all
# the letters of both, and the letters of each stay in their own order.
#
# "ab" and "cd" can make "acbd", but not "adbc"
#
# https://leetcode.com/problems/interleaving-string
# Press Cmd+B to run the tests.


def is_woven(first, second, text):
    if len(first) + len(second) != len(text): return False
    def go(i, j):
        if i + j == len(text): return True
        return i < len(first) and first[i] == text[i + j] and go(i + 1, j) or j < len(second) and second[j] == text[i + j] and go(i, j + 1)
    return go(0, 0)


# ---- Tests ----


def test_example():
    assert is_woven("aabcc", "dbbca", "aadbbcbcac") == True


def test_not_possible():
    assert is_woven("aabcc", "dbbca", "aadbbbaccc") == False


def test_all_empty():
    assert is_woven("", "", "") == True


def test_letters_missing():
    assert is_woven("a", "b", "a") == False


def test_one_is_empty():
    assert is_woven("", "abc", "abc") == True


def test_wrong_order():
    assert is_woven("ab", "cd", "bacd") == False


def test_the_first_that_fits_isnt_best():
    assert is_woven("aab", "aac", "aacaab") == True


def test_long_texts():
    assert is_woven("a" * 25 + "b", "a" * 25 + "c", "a" * 50 + "bd") == False


def test_no_letter_counts_twice():
    assert is_woven("ab", "ab", "abba") == False
