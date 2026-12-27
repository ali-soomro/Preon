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
    from functools import lru_cache
    @lru_cache(None)
    def go(t):
        return not t or any(w in t and go(t.replace(w, "", 1)) for w in words)
    return go(text)
