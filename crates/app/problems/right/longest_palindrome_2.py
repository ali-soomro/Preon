# Longest Palindrome
#
# Use as many of the letters as you can to build a text that reads the same in both
# directions. Return its length. Capital and small letters are different.
#
# "abccccdd" -> 7, for example "dccaccd"
#
# https://leetcode.com/problems/longest-palindrome
# Press Cmd+B to run the tests.


from collections import Counter
def longest(letters):
    odd = sum(n % 2 for n in Counter(letters).values())
    return len(letters) - odd + 1 if odd > 1 else len(letters)


# ---- Tests ----


def test_example():
    assert longest("abccccdd") == 7


def test_one_letter():
    assert longest("a") == 1


def test_all_pairs():
    assert longest("bbcc") == 4


def test_capitals_differ():
    assert longest("Aa") == 1


def test_two_odd_groups():
    assert longest("aaabbb") == 5
