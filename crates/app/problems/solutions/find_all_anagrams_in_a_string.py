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
    from collections import Counter
    need, answer = Counter(word), []
    for i, c in enumerate(text):
        need[c] -= 1
        if not need[c]: del need[c]
        if i >= len(word):
            old = text[i - len(word)]; need[old] += 1
            if not need[old]: del need[old]
        if i >= len(word) - 1 and not need: answer.append(i - len(word) + 1)
    return answer
