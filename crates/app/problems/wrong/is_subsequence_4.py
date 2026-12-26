# Is Subsequence
#
# Return True if you can get part by removing some letters from the text, or none,
# without changing the order of the rest.
#
# "ace" is in "abcde" in this way, but "aec" isn't
#
# https://leetcode.com/problems/is-subsequence
# Press Cmd+B to run the tests.


def is_subsequence(p,t):
    last=-1
    for c in p:
        i=t.find(c)
        if i<=last: return False
        last=i
    return True


# ---- Tests ----


def test_example():
    assert is_subsequence("abc", "ahbgdc") == True


def test_one_letter_missing():
    assert is_subsequence("axc", "ahbgdc") == False


def test_nothing_to_find():
    assert is_subsequence("", "abc") == True


def test_wrong_order():
    assert is_subsequence("ba", "ab") == False


def test_needs_two():
    assert is_subsequence("aa", "ab") == False


def test_all_of_it():
    assert is_subsequence("abc", "abc") == True


def test_empty_text():
    assert is_subsequence("a", "") == False


def test_needs_a_later_copy():
    assert is_subsequence("ba", "aba") == True
