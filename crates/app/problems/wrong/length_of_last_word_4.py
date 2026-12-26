# Length of Last Word
#
# Return how many letters the last word has. Words are separated by one or more
# spaces, and there can be spaces at either end. There's at least one word.
#
# "Hello World" -> 5
#
# https://leetcode.com/problems/length-of-last-word
# Press Cmd+B to run the tests.


def last_word_length(t):
    if t[-1]==' ': t=t[:-1]
    return len(t.split(' ')[-1])


# ---- Tests ----


def test_example():
    assert last_word_length("Hello World") == 5


def test_spaces_at_the_end():
    assert last_word_length("   fly me   to   the moon  ") == 4


def test_several_words():
    assert last_word_length("luffy is still joyboy") == 6


def test_one_letter():
    assert last_word_length("a") == 1


def test_one_letter_and_a_space():
    assert last_word_length("a ") == 1


def test_space_first():
    assert last_word_length("  word") == 4


def test_shorter_than_the_first():
    assert last_word_length("another day") == 3
