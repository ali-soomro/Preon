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
    return [i for i in range(len(text) - len(word) + 1) if sorted(text[i:i + len(word)]) == sorted(word)]
