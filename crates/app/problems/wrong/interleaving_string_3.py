# Interleaving String
#
# Return True if the text can be made by weaving the other two together: it uses all
# the letters of both, and the letters of each stay in their own order.
#
# "ab" and "cd" can make "acbd", but not "adbc"
#
# https://leetcode.com/problems/interleaving-string
# Press Cmd+B to run the tests.


def is_woven(a,b,t):
    def sub(p):
        it=iter(t); return all(c in it for c in p)
    return sorted(a+b)==sorted(t) and sub(a) and sub(b)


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
