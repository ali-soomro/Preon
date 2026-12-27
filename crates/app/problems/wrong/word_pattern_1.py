# Word Pattern
#
# Each letter of the pattern stands for one word of the text. Return True if they
# match up: the same letter is always the same word, different letters are different
# words, and there are as many words as letters.
#
# "abba" and "dog cat cat dog" -> True
#
# https://leetcode.com/problems/word-pattern
# Press Cmd+B to run the tests, which are in tests/test_word_pattern.py.


def follows(pattern, text):
    words, seen = text.split(), {}
    return len(words) == len(pattern) and all(seen.setdefault(a, b) == b for a, b in zip(pattern, words))
