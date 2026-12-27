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
    need = {}
    for c in word:
        need[c] = need.get(c, 0) + 1
    missing, out = len(word), []
    for i, c in enumerate(text):
        if need.get(c, 0) > 0:
            missing -= 1
        need[c] = need.get(c, 0) - 1
        if i >= len(word):
            old = text[i - len(word)]
            if need[old] >= 0:
                missing += 1
            need[old] += 1
        if missing == 0:
            out.append(i - len(word) + 1)
    return out
