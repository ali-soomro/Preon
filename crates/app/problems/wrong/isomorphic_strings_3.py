# Isomorphic Strings
#
# Both texts have the same length. Return True if you can get the second by swapping
# each letter of the first for another one: the same letter always becomes the same
# letter, and two different letters never become the same. A letter may stay as it is.
#
# "egg" and "add" -> True, but "foo" and "bar" -> False
#
# https://leetcode.com/problems/isomorphic-strings
# Press Cmd+B to run the tests, which are in tests/test_isomorphic_strings.py.


def same_shape(a,b):
    from collections import Counter
    return sorted(Counter(a).values())==sorted(Counter(b).values())
