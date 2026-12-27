# Find All Anagrams in a String
#
# Return every position in the text where a rearrangement of the word starts, from
# first to last. It must be quick for long texts too.
#
# "cbaebabacd" and "abc" -> [0, 6], for "cba" and "bac"
#
# https://leetcode.com/problems/find-all-anagrams-in-a-string
# Press Cmd+B to run the tests, which are in tests/test_find_all_anagrams_in_a_string.py.


def find_anagrams(text, word):
    k, out = len(word), []
    need, have = sum(map(ord, word)), 0
    for i, c in enumerate(text):
        have += ord(c)
        if i >= k:
            have -= ord(text[i - k])
        if i >= k - 1 and have == need:
            out.append(i - k + 1)
    return out
