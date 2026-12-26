# Reverse Words in a String
#
# Return the words in the opposite order, with exactly one space between them and none
# at either end. The text can have extra spaces anywhere.
#
# "the sky is blue" -> "blue is sky the"
#
# https://leetcode.com/problems/reverse-words-in-a-string
# Press Cmd+B to run the tests.


def reverse_words(t): return " ".join(t.strip().replace("  "," ").replace("  "," ").split(" ")[::-1])


# ---- Tests ----


def test_example():
    assert reverse_words("the sky is blue") == "blue is sky the"


def test_spaces_around():
    assert reverse_words("  hello world  ") == "world hello"


def test_spaces_between():
    assert reverse_words("a good   example") == "example good a"


def test_one_word():
    assert reverse_words("word") == "word"


def test_one_word_with_spaces():
    assert reverse_words("  word ") == "word"


def test_capitals_and_digits():
    assert reverse_words("Room 42 B") == "B 42 Room"


def test_many_spaces():
    assert reverse_words("a" + " " * 9 + "b") == "b a"
