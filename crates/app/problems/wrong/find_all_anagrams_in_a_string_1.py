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
    k, have, out = len(word), {}, []
    need = set(word)
    for i, c in enumerate(text):
        have[c] = have.get(c, 0) + 1
        if i >= k:
            old = text[i - k]
            have[old] -= 1
            if have[old] == 0:
                del have[old]
        if i >= k - 1 and have.keys() == need:
            out.append(i - k + 1)
    return out
