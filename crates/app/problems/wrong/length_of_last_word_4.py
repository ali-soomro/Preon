# Length of Last Word
#
# Return how many letters the last word has. Words are separated by one or more
# spaces, and there can be spaces at either end. There's at least one word.
#
# "Hello World" -> 5
#
# https://leetcode.com/problems/length-of-last-word
# Press Cmd+B to run the tests, which are in tests/test_length_of_last_word.py.


def last_word_length(t):
    if t[-1]==' ': t=t[:-1]
    return len(t.split(' ')[-1])
