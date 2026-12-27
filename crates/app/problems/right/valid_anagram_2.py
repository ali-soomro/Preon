# Valid Anagram
#
# Return True if the second text uses exactly the same letters as the first, the same
# number of times, in any order. It must be quick for long texts too.
#
# "anagram" and "nagaram" -> True
#
# https://leetcode.com/problems/valid-anagram
# Press Cmd+B to run the tests, which are in tests/test_valid_anagram.py.


def is_anagram(first, second):
    for c in first:
        if c not in second: return False
        second = second.replace(c, "", 1)
    return not second
