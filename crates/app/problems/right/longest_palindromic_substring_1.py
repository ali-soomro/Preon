# Longest Palindromic Substring
#
# Find the longest unbroken piece of the text that reads the same in both directions.
# If several are equally long, any of them is fine.
#
# "babad" -> "bab" or "aba"
#
# https://leetcode.com/problems/longest-palindromic-substring
# Press Cmd+B to run the tests.


def longest_palindrome(text):
    best = ""
    for i in range(len(text)):
        for l, r in ((i, i), (i, i + 1)):
            while l >= 0 and r < len(text) and text[l] == text[r]:
                l -= 1
                r += 1
            if r - l - 1 > len(best):
                best = text[l + 1:r]
    return best


# ---- Tests ----


def test_example():
    assert longest_palindrome("babad") in ("bab", "aba")


def test_even_length():
    assert longest_palindrome("cbbd") == "bb"


def test_one_letter():
    assert longest_palindrome("a") == "a"


def test_all_of_it():
    assert longest_palindrome("racecar") == "racecar"


def test_in_the_middle():
    assert longest_palindrome("xyzabccbaq") == "abccba"


def test_long_text():
    assert longest_palindrome("ab" * 400 + "c" + "ba" * 400) == "ab" * 400 + "c" + "ba" * 400


def test_long_without_one():
    assert len(longest_palindrome("abc" * 700)) == 1


def test_not_just_there_backwards():
    assert longest_palindrome("aacabdkacaa") == "aca"


def test_at_the_start():
    assert longest_palindrome("aab") == "aa"
