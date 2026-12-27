# Reverse Words in a String
#
# Return the words in the opposite order, with exactly one space between them and none
# at either end. The text can have extra spaces anywhere.
#
# "the sky is blue" -> "blue is sky the"
#
# https://leetcode.com/problems/reverse-words-in-a-string
# Press Cmd+B to run the tests, which are in tests/test_reverse_words_in_a_string.py.


def reverse_words(t): return " ".join(t.strip().replace("  "," ").replace("  "," ").split(" ")[::-1])
