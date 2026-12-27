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
    return not text or any(text.startswith(w) and can_split(text[len(w):], words) for w in words)
