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


def follows(p,t):
    w=t.split(); d={}
    return len(p)==len(w) and all(d.setdefault(a,i)==d.setdefault(b,i) for i,(a,b) in enumerate(zip(p,w)))
