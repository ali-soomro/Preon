# Word Break
#
# Return True if the text can be cut into pieces that are all in the list of words. A
# word can be used more than once. Working out the same thing again and again is too
# slow.
#
# "applepenapple" with ["apple", "pen"] -> True
#
# https://leetcode.com/problems/word-break
# Press Cmd+B to run the tests, which are in tests/test_word_break.py.


def can_split(text, words):
    ok = [True]
    for i in range(1, len(text) + 1): ok.append(any(len(w) <= i and ok[i - len(w)] and text[i - len(w):i] == w for w in words))
    return ok[-1]
